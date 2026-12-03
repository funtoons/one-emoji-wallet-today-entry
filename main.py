"""One emoji for your wallet today: a balance melting while its owner smiles."""

from pathlib import Path

EMOJI = "🫠"


def main() -> None:
    # Exactly one emoji and nothing else: no newline, no variation selector.
    assert len(EMOJI) == 1
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(EMOJI.encode("utf-8"))


if __name__ == "__main__":
    main()
