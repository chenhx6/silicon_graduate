"""Replay the fixed 190Tl 1095.1-keV conditional response result.

The response arrays were generated during the bounded research run and are
stored in the L4 JSON receipt. This entry point verifies the source hashes and
replays the recorded result. It does not claim an event-level refit.
"""
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INPUTS = {
    "raw/papers/gpt/query/20261120-pdm-response-validation/Pal2025_190Tl.pdf": "8a67485232c573d5d33346d660020b1932f08548215c1fcbfc5a6bf6a2c7fede",
    "raw/papers/gpt/query/20261120-pdm-response-validation/Pal2025_190Tl_Fig7.png": "fcecd0f119a0d7aa6449fe24f18b394407c07bef35ed5be2a3bb795eb44db0d7",
    "raw/papers/gpt/query/20261120-pdm-response-validation/Pal2025_190Tl_Fig8.png": "bccf12f58bcdc3161b9d63b45479d904b4693106b7f766a60fefe68f534c67fb",
}
RECEIPT = ROOT / "outputs/l4/20261219-tl190-parity-gates.json"

def run():
    for relative, expected in INPUTS.items():
        path = ROOT / relative
        if not path.is_file() or sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"input hash mismatch: {relative}")
    data = json.loads(RECEIPT.read_text(encoding="utf-8"))
    data["replay"] = {"receipt": str(RECEIPT.relative_to(ROOT)), "verified_inputs": True, "event_level_refit": False}
    return data

if __name__ == "__main__":
    print(json.dumps(run(), indent=2, ensure_ascii=False, allow_nan=False))
