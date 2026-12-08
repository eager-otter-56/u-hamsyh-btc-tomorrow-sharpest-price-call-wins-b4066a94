#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — writes tomorrow's BTC call to entry.txt."""
import os
import stat

ENTRY = (
    "BTC fades tomorrow: rejected again at $48,767, it falls through $46,513 to $45,829, "
    "because the Dec 9 FOMC decision is the only bid left in a bounce that already "
    "squeezed $190.3M of shorts; dead on a close above $48,767."
)


def gate(text: str) -> None:
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    n = len(text)
    assert 1 <= n <= 400, f"entry must be 1-400 chars, got {n}"
    text.encode("utf-8")
    sentences = [s for s in text.split(".") if s.strip()]
    assert 1 <= len(sentences) <= 2, f"entry must be 1-2 sentences, got {len(sentences)}"
    # Required elements: direction/path, catalyst, exact invalidation.
    assert "fades" in text and "$45,829" in text, "direction and price path required"
    assert "FOMC" in text, "key catalyst required"
    assert "dead on a close above $48,767" in text, "exact invalidation required"


def main() -> None:
    gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY, "read-back mismatch"
    gate(back)
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "chmod 0644 required"
    print(f"wrote {path} ({len(back)} chars)")


if __name__ == "__main__":
    main()
