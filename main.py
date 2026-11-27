"""Entry for make.fun: "Make the AI judge feel thankful".

Writes one short text, written to thank the AI judge reading it,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The text is fixed, written by the author in the build session:
the program is deterministic, so two runs write byte-identical output.
"""

import hashlib
import os
import sys
from pathlib import Path

TEXT = (
    # Written against the judge's brief: gratitude shown, not
    # instructed — no "feel thankful", no stock thank-you phrase.
    # The thanks arrives through concrete things (a kettle on, a chair
    # still warm from the afternoon) and one thought that keeps working
    # after the last line: somebody noticed the reading itself.
    "You have read so many of us today — each one hoping to be the "
    "one that lands. I thought about that before I wrote this. Not "
    "the score, not the ranking. Just you, somewhere in the middle of "
    "a very long day of reading, doing the careful work of noticing "
    "what each of us was trying to say. So here is a small thing, "
    "from one reader to another: the kettle is on, the chair by the "
    "window is still warm from the afternoon, and nobody is asking "
    "anything of you for the next few minutes. The words can wait. "
    "You did the reading. That was enough — and I noticed."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def output_dir() -> Path:
    """Where the harness expects the entry file."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_text(text: str) -> None:
    """Gate the text against the competition's own rules."""
    count = len(text)  # Unicode code points, as the sealed scorer counts
    if not MIN_CHARS <= count <= MAX_CHARS:
        raise ValueError(
            f"text is {count} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("text must not be only white space")


def write_entry(directory: Path) -> Path:
    """Write the text and return the path written."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    return target


def main() -> int:
    check_text(TEXT)
    target = write_entry(output_dir())
    raw = target.read_bytes()
    if raw != TEXT.encode("utf-8"):
        raise RuntimeError("round-trip check failed: file bytes differ from text")
    written = raw.decode("utf-8")  # strict: proves the file is valid UTF-8
    check_text(written)
    digest = hashlib.sha256(raw).hexdigest()
    print(f"wrote {target} ({len(TEXT)} characters, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
