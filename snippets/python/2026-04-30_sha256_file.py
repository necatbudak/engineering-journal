"""Streaming SHA-256 for a file without loading it into memory."""
import hashlib
import sys


def sha256_file(path, chunk_size=1 << 20):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while chunk := handle.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "README.md"
    print(target, sha256_file(target))
# Reviewed 2026-04-30
