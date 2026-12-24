"""One line spoken by your suitcase right after the trip (<=160 chars).

Candidates weighed:
1. "I carried your souvenirs and got no thanks." - on-brief but generic.
2. "Next trip, pack lighter or carry me yourself." - voice ok, scene missing.
3. Winner below: sat-on-to-close, three snow globes, a week unopened by the door,
   still smelling of airport - specific, recognizable, punchline lands last.
"""
import os

LINE = (
    "You sat on me to close me, stuffed in three snow globes, then left me "
    "unopened by the door for a week — I still smell like the airport floor."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
