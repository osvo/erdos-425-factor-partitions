"""Run the finite checks and compare every archived row and witness."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def replay(name, target, *args):
    output = subprocess.check_output([sys.executable, "-B", name+".py", *args],
                                     cwd=ROOT, text=True)
    reference = (ROOT / target).read_text(encoding="utf-8-sig")
    if output.splitlines() != reference.splitlines():
        raise RuntimeError(f"{target} differs from the computed reference")
    print(target, "OK", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    for item in ("paths", "boxes", "digits", "slopes"):
        replay(item, item+".csv")
    replay("digits", "example.json", "--example")
