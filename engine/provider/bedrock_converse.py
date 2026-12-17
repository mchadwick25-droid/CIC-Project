"""A Bedrock Converse client for models that do not speak the Anthropic
Messages API (DeepSeek V3.2, first). It presents the same
`client.messages.create` / `client.messages.stream` surface the turn path
calls, so a voice model can be swapped under an approved live test without
touching engine/m4.

It is not admitted to the conversation path (spec principle 16c): a new
provider joins that path only after its preflight proves prompt caching
engages and its real invoice reconciles. make_client here therefore refuses
outright unless the command carries a named live test and a cap; the
conversation scope on Render gets no exemption.

Credentials are never handled here; boto3 resolves them from its standard
chain, as engine.provider.bedrock does.
"""
from dataclasses import dataclass, field

import boto3
from botocore.config import Config
from botocore.exceptions import BotoCoreError, ClientError

from engine.provider import guard
from engine.provider.bedrock import ModelResolutionError

READ_TIMEOUT_SECONDS = 90
_STOP_REASONS = {"end_turn": "end_turn", "max_tokens": "max_tokens", "stop_sequence": "stop_sequence"}
_INFERENCE_KEYS = {"max_tokens": "maxTokens", "temperature": "temperature", "top_p": "topP", "stop_sequences": "stopSequences"}
_IGNORED_KEYS = {"model", "system", "messages", "timeout"}


class ConverseRequestError(ValueError):
    """A Messages-API request this adapter cannot carry over faithfully
    (tools, images, an unknown parameter). Raised before any call."""


@dataclass(frozen=True)
class ConverseUsage:
    input_tokens: int
    output_tokens: int
    cache_creation_input_tokens: int
    cache_read_input_tokens: int


@dataclass(frozen=True)
class ConverseTextBlock:
    text: str
    type: str = "text"


@dataclass(frozen=True)
class ConverseMessage:
    model: str
    content: list
    stop_reason: str | None
    usage: ConverseUsage
    latency_ms: int | None = None
    reasoning_text: str = ""
    role: str = "assistant"
    type: str = "message"
    cache_points_sent: int = field(default=0)


def confirm_foundation_model(model_id: str, region: str) -> str:
    """A control-plane lookup, no model spend: the id must name an ACTIVE
    on-demand foundation model in this region. The guard hears the id so an
    approved run names it before its first call."""
    control_plane = boto3.client("bedrock", region_name=region)
    try:
        details = control_plane.get_foundation_model(modelIdentifier=model_id)["modelDetails"]
    except ClientError as error:
        raise ModelResolutionError(f"foundation model {model_id!r} not found in {region}: {error}") from error
    if details.get("modelId") != model_id or "ON_DEMAND" not in details.get("inferenceTypesSupported", []):
        raise ModelResolutionError(f"{model_id!r} is not an on-demand foundation model in {region}")
    if (details.get("modelLifecycle") or {}).get("status") != "ACTIVE":
        raise ModelResolutionError(f"{model_id!r} is not ACTIVE in {region}")
    guard.note_model(model_id)
    return model_id


def _usage(raw: dict) -> ConverseUsage:
    return ConverseUsage(
        input_tokens=int(raw.get("inputTokens") or 0),
        output_tokens=int(raw.get("outputTokens") or 0),
        cache_creation_input_tokens=int(raw.get("cacheWriteInputTokens") or 0),
        cache_read_input_tokens=int(raw.get("cacheReadInputTokens") or 0),
    )


def _blocks(content, *, cache_points: bool) -> list[dict]:
    if isinstance(content, str):
        return [{"text": content}]
    out = []
    for block in content:
        if not isinstance(block, dict) or block.get("type") != "text":
            raise ConverseRequestError(f"only text blocks are carried over, got {block!r:.80}")
        out.append({"text": block["text"]})
        if cache_points and block.get("cache_control"):
            out.append({"cachePoint": {"type": "default"}})
    return out


def to_converse_request(kwargs: dict, *, cache_points: bool) -> dict:
    """The Converse request for one Messages-API call. `cache_control` marks
    become cachePoint blocks only when cache_points is on; otherwise they are
    dropped, since a model without prompt caching may refuse them."""
    unknown = set(kwargs) - _IGNORED_KEYS - set(_INFERENCE_KEYS)
    if unknown:
        raise ConverseRequestError(f"parameters this adapter does not carry over: {sorted(unknown)}")
    request = {
        "modelId": kwargs["model"],
        "messages": [{"role": m["role"], "content": _blocks(m["content"], cache_points=cache_points)} for m in kwargs["messages"]],
        "inferenceConfig": {_INFERENCE_KEYS[k]: v for k, v in kwargs.items() if k in _INFERENCE_KEYS},
    }
    system = kwargs.get("system")
    if system:
        request["system"] = _blocks(system, cache_points=cache_points)
    return request


def _count_cache_points(request: dict) -> int:
    parts = list(request.get("system", [])) + [b for m in request["messages"] for b in m["content"]]
    return sum(1 for b in parts if "cachePoint" in b)


class _ConverseStream:
    def __init__(self, runtime, request: dict):
        self._runtime = runtime
        self._request = request
        self._events = None
        self._text: list[str] = []
        self._reasoning: list[str] = []
        self._stop_reason = None
        self._usage = ConverseUsage(0, 0, 0, 0)
        self._latency_ms = None
        self._done = False

    def __enter__(self):
        try:
            self._events = iter(self._runtime.converse_stream(**self._request)["stream"])
        except (ClientError, BotoCoreError) as error:
            raise RuntimeError(f"Bedrock Converse stream failed to open: {error}") from error
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def _pump(self):
        try:
            for event in self._events:
                if "contentBlockDelta" in event:
                    delta = event["contentBlockDelta"]["delta"]
                    if "text" in delta:
                        self._text.append(delta["text"])
                        yield delta["text"]
                    elif "reasoningContent" in delta:
                        self._reasoning.append(delta["reasoningContent"].get("text", ""))
                elif "messageStop" in event:
                    self._stop_reason = event["messageStop"].get("stopReason")
                elif "metadata" in event:
                    self._usage = _usage(event["metadata"].get("usage", {}))
                    self._latency_ms = (event["metadata"].get("metrics") or {}).get("latencyMs")
        except (ClientError, BotoCoreError) as error:
            raise RuntimeError(f"Bedrock Converse stream failed: {error}") from error
        self._done = True

    @property
    def text_stream(self):
        return self._pump()

    def get_final_message(self) -> ConverseMessage:
        if not self._done:
            for _ in self._pump():
                pass
        return ConverseMessage(
            model=self._request["modelId"],
            content=[ConverseTextBlock("".join(self._text))],
            stop_reason=_STOP_REASONS.get(self._stop_reason, self._stop_reason),
            usage=self._usage,
            latency_ms=self._latency_ms,
            reasoning_text="".join(self._reasoning),
            cache_points_sent=_count_cache_points(self._request),
        )


class ConverseClient:
    """The Messages-API surface over bedrock-runtime Converse. Text only."""

    def __init__(self, runtime, *, cache_points: bool):
        self._runtime = runtime
        self.cache_points = cache_points
        self.messages = self

    def create(self, **kwargs) -> ConverseMessage:
        request = to_converse_request(kwargs, cache_points=self.cache_points)
        try:
            response = self._runtime.converse(**request)
        except (ClientError, BotoCoreError) as error:
            raise RuntimeError(f"Bedrock Converse call failed: {error}") from error
        parts = response["output"]["message"]["content"]
        return ConverseMessage(
            model=request["modelId"],
            content=[ConverseTextBlock("".join(p["text"] for p in parts if "text" in p))],
            stop_reason=_STOP_REASONS.get(response.get("stopReason"), response.get("stopReason")),
            usage=_usage(response.get("usage", {})),
            latency_ms=(response.get("metrics") or {}).get("latencyMs"),
            reasoning_text="".join((p.get("reasoningContent") or {}).get("reasoningText", {}).get("text", "") for p in parts),
            cache_points_sent=_count_cache_points(request),
        )

    def stream(self, **kwargs) -> _ConverseStream:
        return _ConverseStream(self._runtime, to_converse_request(kwargs, cache_points=self.cache_points))


def make_client(region: str, *, cache_points: bool = False):
    """A capped, announcing Converse client for an approved live test, and
    nothing else: no retries (a retried request is billed again), and no
    client at all for the conversation path."""
    live_test = guard.admit()
    if live_test is None:
        raise guard.LiveTestGuardError("the Converse route is not admitted to the conversation path; it runs only under a named, capped live test")
    runtime = boto3.client(
        "bedrock-runtime", region_name=region,
        config=Config(retries={"max_attempts": 1, "mode": "standard"}, read_timeout=READ_TIMEOUT_SECONDS),
    )
    return guard.wrap(ConverseClient(runtime, cache_points=cache_points), live_test, provider="bedrock", region=region)

