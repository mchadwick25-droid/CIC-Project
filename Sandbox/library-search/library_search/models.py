"""Open local models: pinned revisions, licences, and the onnxruntime wrappers. Nothing here reaches the network except fetch()."""
import hashlib
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

import numpy as np


@dataclass(frozen=True)
class ModelSpec:
    name: str
    kind: str
    repo: str
    revision: str
    licence: str
    onnx: str
    tokenizer: str
    dim: int = 0
    pooling: str = "cls"
    query_prefix: str = ""
    passage_prefix: str = ""
    max_tokens: int = 512
    languages: str = "eng"

    @property
    def key(self) -> str:
        return f"{self.name}@{self.revision[:10]}"


SPECS = {s.name: s for s in (
    ModelSpec("bge-small-en-v1.5", "embedder", "BAAI/bge-small-en-v1.5", "5c38ec7c405ec4b44b94cc5a9bb96e735b38267a", "MIT",
              "onnx/model.onnx", "tokenizer.json", 384, "cls", "Represent this sentence for searching relevant passages: "),
    ModelSpec("bge-small-int8", "embedder", "Xenova/bge-small-en-v1.5", "ea104dacec62c0de699686887e3f920caeb4f3e3", "MIT",
              "onnx/model_int8.onnx", "tokenizer.json", 384, "cls", "Represent this sentence for searching relevant passages: "),
    ModelSpec("bge-base-en-v1.5", "embedder", "BAAI/bge-base-en-v1.5", "a5beb1e3e68b9ab74eb54cfd186867f64f240e1a", "MIT",
              "onnx/model.onnx", "tokenizer.json", 768, "cls", "Represent this sentence for searching relevant passages: "),
    ModelSpec("multilingual-e5-small", "embedder", "intfloat/multilingual-e5-small", "614241f622f53c4eeff9890bdc4f31cfecc418b3", "MIT",
              "onnx/model.onnx", "onnx/tokenizer.json", 384, "mean", "query: ", "passage: ", languages="multi"),
    ModelSpec("multilingual-e5-base", "embedder", "intfloat/multilingual-e5-base", "d128750597153bb5987e10b1c3493a34e5a4502a", "MIT",
              "onnx/model.onnx", "onnx/tokenizer.json", 768, "mean", "query: ", "passage: ", languages="multi"),
    ModelSpec("arctic-embed-m-v2", "embedder", "Snowflake/snowflake-arctic-embed-m-v2.0", "95c2741480856aa9666782eb4afe11959938017f",
              "Apache-2.0", "onnx/model_int8.onnx", "tokenizer.json", 768, "cls", "query: ", languages="multi"),
    ModelSpec("bge-m3", "embedder", "Xenova/bge-m3", "4de13258303883538bd53b696b452bf8099f0858", "MIT",
              "onnx/sentence_transformers_int8.onnx", "tokenizer.json", 1024, "cls", languages="multi"),
    ModelSpec("sphilberta", "embedder", "bowphs/SPhilBerta", "5d0736d2df4063b862e186e7224e3066cd16ad2c", "Apache-2.0",
              "", "tokenizer.json", 768, "mean", languages="eng lat grc"),
    ModelSpec("minilm-l6-msmarco", "reranker", "cross-encoder/ms-marco-MiniLM-L6-v2", "233902d25c440f23af6f7d6e94d2946bac0bee0a",
              "Apache-2.0", "onnx/model.onnx", "tokenizer.json"),
    ModelSpec("gte-reranker-modernbert", "reranker", "Alibaba-NLP/gte-reranker-modernbert-base", "f7481e6055501a30fb19d090657df9ec1f79ab2c",
              "Apache-2.0", "onnx/model.onnx", "tokenizer.json"),
    ModelSpec("mxbai-rerank-xsmall", "reranker", "mixedbread-ai/mxbai-rerank-xsmall-v1", "b5c6e9da73abc3711f593f705371cdbe9e0fe422",
              "Apache-2.0", "onnx/model.onnx", "tokenizer.json"),
    ModelSpec("bge-reranker-base", "reranker", "BAAI/bge-reranker-base", "2cfc18c9415c912f9d8155881c133215df768a70",
              "MIT", "onnx/model.onnx", "tokenizer.json", languages="multi"),
    ModelSpec("mmarco-minilm-l12", "reranker", "cross-encoder/mmarco-mMiniLMv2-L12-H384-v1", "1427fd652930e4ba29e8149678df786c240d8825",
              "Apache-2.0", "onnx/model.onnx", "tokenizer.json", languages="multi"),
)}


def fetch(name: str, root: Path, attempts: int = 8) -> Path:
    """Downloads a model's two files at the pinned revision into root/name, once."""
    spec, folder = SPECS[name], root / name
    if not spec.onnx:
        if (folder / "model.onnx").is_file():
            return folder
        raise ValueError(f"{name} is published without an ONNX file; run library_search.export_model first")
    folder.mkdir(parents=True, exist_ok=True)
    for remote, local in ((spec.onnx, "model.onnx"), (spec.tokenizer, "tokenizer.json")):
        target = folder / local
        if target.is_file():
            continue
        url = f"https://huggingface.co/{spec.repo}/resolve/{spec.revision}/{remote}"
        for attempt in range(attempts):
            try:
                partial = target.with_suffix(target.suffix + ".part")
                urllib.request.urlretrieve(url, partial)
                partial.rename(target)
                break
            except urllib.error.HTTPError as error:
                if error.code != 429 or attempt == attempts - 1:
                    raise
                time.sleep(20 * (attempt + 1))
    return folder


def file_hash(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


class _OrtBackend:
    def __init__(self, path: Path, threads: int):
        import onnxruntime as ort

        options = ort.SessionOptions()
        options.log_severity_level = 3
        options.intra_op_num_threads = threads
        self._session = ort.InferenceSession(str(path), options, providers=["CPUExecutionProvider"])
        self.inputs = {i.name for i in self._session.get_inputs()}

    def run(self, feeds: Sequence[dict]) -> list[np.ndarray]:
        return [self._session.run(None, feed)[0] for feed in feeds]


class _OpenVinoBackend:
    """Uses the processor's matrix units when it has them; several batches run at once."""

    def __init__(self, path: Path, threads: int):
        import openvino as ov

        core = ov.Core()
        precision = "bf16" if "BF16" in core.get_property("CPU", "OPTIMIZATION_CAPABILITIES") else "f32"
        self._model = core.compile_model(str(path), "CPU", {"INFERENCE_PRECISION_HINT": precision, "NUM_STREAMS": threads,
                                                            "INFERENCE_NUM_THREADS": threads})
        self._queue = ov.AsyncInferQueue(self._model)
        self.inputs = {i.get_any_name() for i in self._model.inputs}

    def run(self, feeds: Sequence[dict]) -> list[np.ndarray]:
        results: list = [None] * len(feeds)

        def keep(request, index):
            results[index] = np.array(request.get_output_tensor(0).data, dtype=np.float32)

        self._queue.set_callback(keep)
        for index, feed in enumerate(feeds):
            self._queue.start_async(feed, index)
        self._queue.wait_all()
        return results


def _backend(path: Path, threads: int):
    try:
        return _OpenVinoBackend(path, threads)
    except ImportError:
        return _OrtBackend(path, threads)


class _Model:
    def __init__(self, spec: ModelSpec, root: Path, threads: int = 3):
        from tokenizers import Tokenizer

        folder = root / spec.name
        if not (folder / "model.onnx").is_file():
            raise FileNotFoundError(f"{folder}/model.onnx is missing; run the fetch-models command")
        self.spec = spec
        self._backend = _backend(folder / "model.onnx", threads)
        self._tok = Tokenizer.from_file(str(folder / "tokenizer.json"))
        self._tok.enable_truncation(spec.max_tokens)
        self._tok.enable_padding(pad_id=self._pad_id(), pad_token=self._pad_token())

    def _pad_token(self) -> str:
        return next((t for t in ("<pad>", "[PAD]") if self._tok.token_to_id(t) is not None), "[PAD]")

    def _pad_id(self) -> int:
        return self._tok.token_to_id(self._pad_token()) or 0

    def _feed(self, encodings) -> dict:
        feed = {"input_ids": np.array([e.ids for e in encodings], dtype=np.int64),
                "attention_mask": np.array([e.attention_mask for e in encodings], dtype=np.int64),
                "token_type_ids": np.array([e.type_ids for e in encodings], dtype=np.int64)}
        return {k: v for k, v in feed.items() if k in self._backend.inputs}

    def token_count(self, text: str) -> int:
        return sum(self._tok.encode(text).attention_mask)


class Embedder(_Model):
    """Unit-length vectors, so a dot product is the cosine."""
    batch = 8
    group = 64

    def _pool(self, hidden: np.ndarray, mask: np.ndarray) -> np.ndarray:
        if hidden.ndim == 3 and self.spec.pooling == "mean":
            weights = mask[:, :, None].astype(np.float32)
            hidden = (hidden * weights).sum(1) / weights.sum(1)
        elif hidden.ndim == 3:
            hidden = hidden[:, 0, :]
        return hidden / np.linalg.norm(hidden, axis=1, keepdims=True)

    def _embed(self, texts: Sequence[str]) -> np.ndarray:
        out = np.zeros((len(texts), self.spec.dim), dtype=np.float32)
        order = sorted(range(len(texts)), key=lambda i: len(texts[i]))
        chunks = [order[i:i + self.batch] for i in range(0, len(order), self.batch)]
        for start in range(0, len(chunks), self.group):
            group = chunks[start:start + self.group]
            feeds = [self._feed(self._tok.encode_batch([texts[i] for i in chunk])) for chunk in group]
            for chunk, feed, hidden in zip(group, feeds, self._backend.run(feeds)):
                out[chunk] = self._pool(hidden, feed["attention_mask"])
        return out

    def embed_passages(self, texts: Sequence[str]) -> np.ndarray:
        return self._embed([self.spec.passage_prefix + t for t in texts])

    def embed_query(self, text: str) -> np.ndarray:
        return self._embed([self.spec.query_prefix + text])[0]


class Reranker(_Model):
    batch = 8

    def score(self, query: str, texts: Sequence[str]) -> list[float]:
        """One relevance score per text, read up to the model's input limit."""
        scores = np.zeros(len(texts), dtype=np.float32)
        order = sorted(range(len(texts)), key=lambda i: len(texts[i]))
        chunks = [order[i:i + self.batch] for i in range(0, len(order), self.batch)]
        feeds = [self._feed(self._tok.encode_batch([(query, texts[i]) for i in chunk])) for chunk in chunks]
        for chunk, logits in zip(chunks, self._backend.run(feeds)):
            scores[chunk] = logits[:, 0]
        return scores.tolist()


def load(name: str, root: Path, threads: int = 3):
    spec = SPECS[name]
    return (Embedder if spec.kind == "embedder" else Reranker)(spec, root, threads)
