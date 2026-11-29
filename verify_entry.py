"""Check the entry's encoding, constraints, and deterministic output."""

import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parent


def validate(data: bytes) -> str:
    text = data.decode("utf-8", errors="strict")
    if not 1 <= len(text) <= 200:
        raise ValueError("Output must contain 1–200 characters")
    if not text.strip() or text.splitlines() != [text]:
        raise ValueError("Output must be one nonblank line without a trailing newline")
    return text


def main() -> int:
    scratch = ROOT / ".verify"
    hashes = ["unavailable", "unavailable"]
    created = False
    failure = None
    try:
        # Refuse to remove any pre-existing directory or its contents.
        scratch.mkdir(exist_ok=False)
        created = True
        outputs = []
        for index, name in enumerate(("first", "second")):
            output_dir = scratch / name
            output_dir.mkdir(exist_ok=False)
            env = os.environ.copy()
            env["OUTPUT_DIR"] = str(output_dir)
            subprocess.run(
                [sys.executable, str(ROOT / "main.py")],
                cwd=ROOT, env=env, check=True, capture_output=True,
            )
            data = (output_dir / "entry.txt").read_bytes()
            hashes[index] = hashlib.sha256(data).hexdigest()
            validate(data)
            outputs.append(data)
        if outputs[0] != outputs[1]:
            raise ValueError("The two outputs differ")
        if outputs[0] != (ROOT / "entry.txt").read_bytes():
            raise ValueError("The checked-in entry differs from the generated entry")
    except Exception as exc:
        failure = f"{type(exc).__name__}: {exc}"
    finally:
        if created:
            try:
                shutil.rmtree(scratch)
            except OSError as exc:
                failure = f"Cleanup failed: {exc}"
    print("PASS" if failure is None else f"FAIL: {failure}")
    print(f"SHA-256 first:  {hashes[0]}")
    print(f"SHA-256 second: {hashes[1]}")
    return 0 if failure is None else 1


if __name__ == "__main__":
    raise SystemExit(main())
