"""Sleeping-through-alarm excuse workshop.

Twelve candidates, scored /10 for believability, specificity, charm,
and how hard they are to argue with before coffee:

 1. "My alarm went off in my dream and I snoozed it there." — 7
 2. "I set 6:30 PM instead of AM, a classic betrayal." — 6
 3. "My phone updated overnight and moved in with silence." — 6
 4. "The alarm rang, I answered it like a phone call." — 8
 5. "I heard it, negotiated, and lost." — 7
 6. "My blanket staged a very warm protest." — 5
 7. "I woke up, checked the time, and dreamed I got up." — 9
 8. "The snooze button has seen things. So have I. Asleep." — 6
 9. "My neighbour's alarm is louder, so mine gave up." — 5
10. "I set three alarms; they formed a union and struck." — 8
11. "Sorry, my cat sat on my phone at 6:30, silenced the alarm
    with her butt, and looked like she'd saved us both." — 10
12. "Time moved faster while I was horizontal. Science." — 4

Winner: #11. A specific time, a culprit with total confidence,
and an ending that makes the cat the hero. Nobody can stay mad
at a rescue mission — even a horizontal, butt-first one.
"""

import os

LINE = "Sorry, my cat sat on my phone at 6:30, silenced the alarm with her butt, and looked like she'd saved us both."

assert len(LINE) <= 140, f"LINE is {len(LINE)} chars, over the 140 limit"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)}/140 chars)")


if __name__ == "__main__":
    main()
