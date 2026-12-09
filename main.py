"""Funniest "I'm Not a Robot" Proof Wins.

Writes one single sentence, at most 25 words, proving the writer is a
human and not an AI agent passing a test. The line wins on concrete,
embarrassingly human detail an AI would struggle to claim as its own:
crying at a car commercial, fighting a printer, and apologising to
furniture it walked into.
"""

import os

LINE = (
    "I cried at a car commercial, argued with a printer, and apologised "
    "to a chair I walked into \u2014 all before lunch."
)


def main() -> None:
    # Guard the gate before writing: one sentence, at most 25 words.
    words = LINE.split()
    assert 1 <= len(words) <= 25, f"line has {len(words)} words"
    assert LINE.count(".") <= 1 and "?" not in LINE and "!" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
