"""The Converse adapter. No network and no model call: bedrock-runtime and
the control plane are fakes that record what reaches them."""
import json
import sys
from types import SimpleNamespace

import pytest

from engine.provider import bedrock_converse, guard

DEEPSEEK = "deepseek.v3.2"
APPROVED = ["--live-test", "converse proof", "--cap-usd", "1.00"]


@pytest.fixture(autouse=True)
def _clean_guard(monkeypatch, tmp_path):
    monkeypatch.setenv(guard.LEDGER_ENV, str(tmp_path / "ledger.jsonl"))
    monkeypatch.setattr(guard, "_emit", lambda text: None)
    guard.reset_for_tests()
    yield
    guard.reset_for_tests()


class _Runtime:
    def __init__(self, usage=None):
        self.requests = []
        self.usage = usage or {"inputTokens": 1000, "outputTokens": 50}

    def converse(self, **request):
        self.requests.append(request)
        return {
            "output": {"message": {"role": "assistant", "content": [{"text": "Peace to you."}]}},
            "stopReason": "end_turn", "usage": self.usage, "metrics": {"latencyMs": 120},
        }

    def converse_stream(self, **request):
        self.requests.append(request)
        return {"stream": [
            {"messageStart": {"role": "assistant"}},
            {"contentBlockDelta": {"delta": {"text": "Peace "}}},
            {"contentBlockDelta": {"delta": {"text": "to you."}}},
            {"messageStop": {"stopReason": "max_tokens"}},
            {"metadata": {"usage": self.usage, "metrics": {"latencyMs": 300}}},
        ]}


@pytest.fixture
def runtime(monkeypatch):
    fake = _Runtime()

    def client(service, **kwargs):
        if service == "bedrock-runtime":
            return fake
        return SimpleNamespace(get_foundation_model=lambda modelIdentifier: {"modelDetails": {
            "modelId": modelIdentifier, "inferenceTypesSupported": ["ON_DEMAND"], "modelLifecycle": {"status": "ACTIVE"}}})

    monkeypatch.setattr(bedrock_converse.boto3, "client", client)
    return fake


def _voice_kwargs():
    return {
        "model": DEEPSEEK, "max_tokens": 2048, "timeout": 90.0,
        "system": [
            {"type": "text", "text": "shape", "cache_control": {"type": "ephemeral"}},
            {"type": "text", "text": "world", "cache_control": {"type": "ephemeral"}},
            {"type": "text", "text": "directive"},
        ],
        "messages": [{"role": "user", "content": "evidence\nquestion"}],
    }


def test_without_both_flags_no_client_is_built(runtime, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["prog"])
    with pytest.raises(SystemExit):
        bedrock_converse.make_client("us-east-1")
    assert runtime.requests == []


def test_the_conversation_scope_on_render_is_refused(runtime, monkeypatch):
    monkeypatch.setenv(guard.RENDER_ENV, "true")
    monkeypatch.setattr(sys, "argv", ["prog"])
    with guard.conversation_scope(), pytest.raises(guard.LiveTestGuardError):
        bedrock_converse.make_client("us-east-1")


def test_the_voice_request_carries_over_without_cache_points_by_default():
    request = bedrock_converse.to_converse_request(_voice_kwargs(), cache_points=False)
    assert request == {
        "modelId": DEEPSEEK,
        "system": [{"text": "shape"}, {"text": "world"}, {"text": "directive"}],
        "messages": [{"role": "user", "content": [{"text": "evidence\nquestion"}]}],
        "inferenceConfig": {"maxTokens": 2048},
    }


def test_cache_marks_become_cache_points_when_asked():
    request = bedrock_converse.to_converse_request(_voice_kwargs(), cache_points=True)
    assert request["system"] == [{"text": "shape"}, {"cachePoint": {"type": "default"}}, {"text": "world"}, {"cachePoint": {"type": "default"}}, {"text": "directive"}]


def test_a_request_it_cannot_carry_over_is_refused_before_the_call():
    with pytest.raises(bedrock_converse.ConverseRequestError):
        bedrock_converse.to_converse_request({**_voice_kwargs(), "tools": [{}]}, cache_points=False)
    with pytest.raises(bedrock_converse.ConverseRequestError):
        bedrock_converse.to_converse_request({**_voice_kwargs(), "messages": [{"role": "user", "content": [{"type": "image"}]}]}, cache_points=False)


def test_a_capped_stream_reads_like_the_messages_api_and_is_priced(runtime, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["prog", *APPROVED])
    bedrock_converse.confirm_foundation_model(DEEPSEEK, "us-east-1")
    client = bedrock_converse.make_client("us-east-1")
    with client.messages.stream(**_voice_kwargs()) as stream:
        assert "".join(stream.text_stream) == "Peace to you."
        final = stream.get_final_message()
    assert final.content[0].type == "text" and final.content[0].text == "Peace to you."
    assert final.stop_reason == "max_tokens"
    assert final.usage.input_tokens == 1000 and final.usage.cache_read_input_tokens == 0
    summary = guard.run_summary()
    assert summary["model_ids"] == [DEEPSEEK]
    assert summary["priced_total_usd"] == pytest.approx(1000 * 0.62e-6 + 50 * 1.85e-6, abs=1e-6)


def test_create_returns_text_and_cache_usage(runtime, monkeypatch):
    runtime.usage = {"inputTokens": 10, "outputTokens": 5, "cacheReadInputTokens": 900, "cacheWriteInputTokens": 0}
    monkeypatch.setattr(sys, "argv", ["prog", *APPROVED])
    bedrock_converse.confirm_foundation_model(DEEPSEEK, "us-east-1")
    message = bedrock_converse.make_client("us-east-1", cache_points=True).messages.create(**_voice_kwargs())
    assert message.content[0].text == "Peace to you."
    assert message.usage.cache_read_input_tokens == 900
    assert message.cache_points_sent == 2
    ledger = [json.loads(line) for line in open(guard.ledger_path(), encoding="utf-8")]
    assert {e["live_test"] for e in ledger} == {"converse proof"}


def test_a_transport_error_surfaces_as_a_failed_voice_call(runtime, monkeypatch):
    from botocore.exceptions import ClientError

    def refuse(**request):
        raise ClientError({"Error": {"Code": "ThrottlingException", "Message": "slow down"}}, "ConverseStream")

    runtime.converse_stream = refuse
    monkeypatch.setattr(sys, "argv", ["prog", *APPROVED])
    bedrock_converse.confirm_foundation_model(DEEPSEEK, "us-east-1")
    client = bedrock_converse.make_client("us-east-1")
    with pytest.raises(RuntimeError):
        with client.messages.stream(**_voice_kwargs()) as stream:
            list(stream.text_stream)
