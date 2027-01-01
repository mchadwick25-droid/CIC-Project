"""Writes a published sentence model that has no ONNX file as <models>/<name>/model.onnx. Needs torch, transformers and huggingface_hub.

  python -m library_search.export_model sphilberta --models DIR
"""
import argparse
import shutil
from pathlib import Path

from .models import SPECS


def export(name: str, root: Path) -> Path:
    import torch
    from huggingface_hub import hf_hub_download
    from transformers import AutoModel

    spec, folder = SPECS[name], root / name
    folder.mkdir(parents=True, exist_ok=True)
    model = AutoModel.from_pretrained(spec.repo, revision=spec.revision).eval()

    class Hidden(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.model = model

        def forward(self, input_ids, attention_mask):
            return self.model(input_ids=input_ids, attention_mask=attention_mask).last_hidden_state

    ids = torch.ones((2, 8), dtype=torch.long)
    axes = {0: "batch", 1: "tokens"}
    torch.onnx.export(Hidden(), (ids, ids), str(folder / "model.onnx"), input_names=["input_ids", "attention_mask"], output_names=["hidden"],
                      dynamic_axes={"input_ids": axes, "attention_mask": axes, "hidden": axes}, opset_version=17, dynamo=False)
    shutil.copy(hf_hub_download(spec.repo, spec.tokenizer, revision=spec.revision), folder / "tokenizer.json")
    return folder


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("name", choices=[n for n, s in SPECS.items() if not s.onnx])
    parser.add_argument("--models", type=Path, required=True)
    given = parser.parse_args()
    print(export(given.name, given.models))
