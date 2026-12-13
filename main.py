"""Write Geralt's validated review as UTF-8 bytes without a trailing newline."""

import os
from pathlib import Path


RATING = "★☆☆☆☆"
COMPLAINT = "Made me play 86 rounds of Gwent and loot a widow's last onion."
QUEST = "My quest log says 'Find Ciri.' That's my daughter."
PUNCHLINE = "Should put her on a card. He finds those."
ENTRY = " ".join((RATING, COMPLAINT, QUEST, PUNCHLINE))


def validated_entry_bytes(entry: str) -> bytes:
    """Validate the single-line entry and return its exact UTF-8 encoding."""
    if not 1 <= len(entry) <= 199:
        raise ValueError("Entry must contain 1–199 characters.")
    if entry.endswith(("\r", "\n")):
        raise ValueError("Entry must not have a trailing newline.")
    if entry.splitlines() != [entry]:
        raise ValueError("Entry must be a single line.")
    encoded = entry.encode("utf-8", errors="strict")
    if encoded.decode("utf-8", errors="strict") != entry:
        raise ValueError("Entry must round-trip through UTF-8.")
    return encoded


def main() -> None:
    encoded = validated_entry_bytes(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(encoded)


if __name__ == "__main__":
    main()
