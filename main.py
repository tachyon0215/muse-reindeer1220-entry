"""One Image: Santa's Reindeer Caught Napping on the Job.

Wordless comedy image: the reindeer who should be pulling the sleigh
has climbed into the passenger seat and fallen asleep among the
gifts, harness half on, one strap dangling unbuckled toward the
empty shafts, while Santa stands in the snow holding the slack
reins. Seven scene concepts were scored against the judge brief
(see SELECTION.md); the generated frame was revised once to fill
the frame and make the half-on harness and Santa's exasperation
clearer, then resized to 1024x1024 and palette-quantized to a
525,840-byte PNG under the 1 MiB gate. This entrypoint copies the
bundled image untouched. Standard library only, no network.
"""

import os
import sys


def resolve_source() -> str:
    # The image ships beside this entrypoint in the repository.
    base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, "entry.png")


def main() -> int:
    src = resolve_source()
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(src, "rb") as f:
        payload = f.read()
    assert payload[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert len(payload) <= 1_048_576, "entry.png exceeds the 1 MiB gate"
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as f:
        f.write(payload)
    os.chmod(dst, 0o644)
    print(f"copied {src} -> {dst} ({len(payload)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
