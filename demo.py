"""Exercise the original frame-reference validator on a synthetic image."""
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from validator import validate


def main():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "red-square.ppm"
        path.write_bytes(b"P6\n2 2\n255\n" + bytes([255, 0, 0]) * 4)
        frames = [{"id": "F01", "path": str(path),
                   "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}]
        cases = [
            ("listed frame", "A red square.", ["F01"], True),
            ("timestamp as ID", "A red square.", ["00:04"], False),
            ("invented ID", "A red square.", ["F02"], False),
            ("unsupported claim", "A blue bird.", ["F01"], True),
        ]
        for name, answer, ids, expected in cases:
            raw = json.dumps({"answer": answer, "frame_ids": ids, "uncertain": False})
            result = validate(raw, frames)
            assert (result["status"] != "reject") == expected, (name, result)
            print(f"{name:20} {result}")


if __name__ == "__main__":
    main()
