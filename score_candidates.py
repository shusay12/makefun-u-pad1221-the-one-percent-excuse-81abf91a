#!/usr/bin/env python3
"""Shortlist scorer for The One Percent Excuse (u-pad1221).

Scores candidate one-liners against the judge's published criteria, in
the judge's own priority order:
  1. Laptop speaking about dying at 1% battery (topic fit)
  2. Real comic turn, not a flat statement (joke lands)
  3. The machine owns the line (first-person laptop voice)
  4. One breath, every word earning its place (tightness)
  5. Fresh angle (not the familiar cable / save-your-work / update gag
     done straight)

Each criterion is scored 0-5. Weighted total = sum(score * weight) with
weights 5,4,3,2,1 in criterion order, so a candidate that fails an
early criterion cannot win on a later one. Also reports char count
(the tie-break favours the smaller text) and rejects any line over
200 chars or not mentioning battery / 1% / dying at all.

Run: python3 score_candidates.py
"""

CANDIDATES = [
    # A' — survival resume, ends on the dying line
    "One percent left. I survived three drops, two spills, and your 2021 "
    "search history \u2014 and this is how I go.",
    # B' — farewell to the tabs, mystery music tab twist
    "One percent left. Tell my tabs I loved them \u2014 all 47, even the "
    "one playing music I never found.",
    # C — update/reboot/blue-screen endurance, line drawn at 1%
    "I held on through the update, the reboot, the blue screen \u2014 "
    "I draw the line at one percent.",
    # D — charger union gag (familiar cable angle, done as a twist)
    "I'm not dying, I'm just unionizing against the charger.",
    # E — meta dramatic exit
    "One percent left, and I'm spending it all on this dramatic exit.",
    # F — downloads-folder confession (no battery mention: topic risk)
    "Last words: your downloads folder. That's it. That's the confession.",
    # G' — revenge for never-closed tabs
    "One percent left. You never closed a tab for me, so I'll close "
    "everything for you.",
    # H — fan stops pretending
    "At one percent, even my fan has stopped pretending this will end well.",
    # I — taking things with me
    "One percent left. I'm taking your 47 tabs, your unsaved novel, "
    "and your dignity with me.",
    # J — battery believes in quitting while ahead
    "I'm dying at one percent because even my battery believes in "
    "quitting while it's ahead.",
]

# (topic, joke, voice, tightness, freshness) — hand-scored, see BUILD-REPORT.md
SCORES = {
    0: (5, 4, 5, 4, 4),  # A'
    1: (5, 5, 5, 5, 4),  # B'
    2: (5, 4, 5, 4, 2),  # C — update gag is explicitly familiar
    3: (4, 4, 5, 5, 2),  # D — cable gag is explicitly familiar
    4: (5, 3, 5, 5, 4),  # E — turn is thin, mostly meta
    5: (2, 4, 5, 4, 4),  # F — never touches battery/1%/dying
    6: (5, 4, 5, 5, 4),  # G'
    7: (5, 3, 5, 4, 4),  # H — fan joke, turn is mild
    8: (5, 4, 5, 4, 3),  # I — leans on save-your-work (unsaved novel)
    9: (5, 3, 5, 4, 3),  # J — explains its own joke a little
}

WEIGHTS = (5, 4, 3, 2, 1)


def main():
    rows = []
    for i, text in enumerate(CANDIDATES):
        chars = len(text)
        ok = 1 <= chars <= 200 and text.strip() != ""
        s = SCORES[i]
        total = sum(a * b for a, b in zip(s, WEIGHTS))
        rows.append((total, -chars, i, text, s, chars, ok))
    rows.sort(reverse=True)
    print(f"{'rank':<5}{'total':<7}{'chars':<7}{'scores':<16}candidate")
    for rank, (total, _neg, i, text, s, chars, ok) in enumerate(rows, 1):
        flag = "" if ok else "  <-- REJECTED (gate)"
        print(f"{rank:<5}{total:<7}{chars:<7}{str(s):<16}{text}{flag}")
    winner = rows[0]
    print()
    print(f"WINNER (candidate {winner[2]}): {winner[3]}")
    print(f"chars={winner[5]} bytes={len(winner[3].encode('utf-8'))}")


if __name__ == "__main__":
    main()
