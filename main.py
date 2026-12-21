"""Write one excuse for sleeping through an alarm to /output/entry.txt.

Shortlist workshopped against the judge brief (fresh, specific, mutterable):
- dreaming I snoozed the alarm and waking proud I'd handled it
- my pillow making a counteroffer with better terms than my job
- five alarms feeling like trailers before the feature
- blaming future-me, forgetting I was future-me
The cat line won: a believable, visual detail with a fast payoff.
"""

from pathlib import Path

LINE = (
    "Sorry, my cat sat on my phone at 6:30, silenced the alarm with her "
    "butt, and looked like she'd saved us both."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
