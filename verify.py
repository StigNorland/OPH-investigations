"""Check the extracted archive against its manifest without running any experiment."""

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def verify(root=ROOT):
    expected = set()
    for row in (root / "SHA256SUMS").read_text().splitlines():
        digest, name = row.split("  ", 1)
        path = Path(name)
        if path.parts[0] != "archive" or ".." in path.parts or path in expected:
            raise ValueError(f"Invalid or duplicate archive path {name}")
        file = root / path
        if (
            not file.is_file()
            or hashlib.sha256(file.read_bytes()).hexdigest() != digest
        ):
            raise ValueError(f"Missing or changed file {name}")
        expected.add(path)
    actual = set()
    for file in (root / "archive").rglob("*"):
        if file.is_symlink():
            raise ValueError(f"Unexpected symlink {file}")
        if file.is_file():
            actual.add(file.relative_to(root))
    if not expected or actual != expected:
        raise ValueError(f"Archive inventory mismatch {actual ^ expected}")
    return len(expected)


if __name__ == "__main__":
    print(f"Verified {verify()} archived files.")
