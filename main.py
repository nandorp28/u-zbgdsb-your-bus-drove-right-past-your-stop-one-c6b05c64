"""Write the bus's one-sentence excuse to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "My timetable had me at your stop at 7:41, you waved at 7:42, "
    "so I rolled on — I have waited eleven years to catch a human "
    "being late for once."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Guard the gate: one sentence, within the 280-character limit.
    assert 1 <= len(SENTENCE) <= 280
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
