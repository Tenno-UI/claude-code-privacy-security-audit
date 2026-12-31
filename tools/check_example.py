"""Check the repository example only. No account or software settings are read."""

import json
from pathlib import Path


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate property in the example")
    return obj


def main():
    root = Path(__file__).resolve().parents[1]
    folder = root / "examples"
    path = folder / "local-rules.json"
    if folder.is_symlink() or path.is_symlink() or path.resolve() != path:
        raise SystemExit("Expected an ordinary example file")
    expected = {
        "ENABLE_CODE_SECURITY_REVIEW": "0",
        "ENABLE_STOP_REVIEW": "0",
        "ENABLE_COMMIT_REVIEW": "0",
        "SG_PUSH_SWEEP": "0",
    }
    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if data != {"env": expected}:
        raise SystemExit("Unexpected example fields or values")
    print("PASS: the sample has the four documented options. No settings were changed.")


if __name__ == "__main__":
    main()
