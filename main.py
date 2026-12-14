"""Your Fridge Light Saw Everything at 3 A.M.

Gate: entry.txt 1-160 chars. Judge: fridge light's own voice, named
leftover, mumbled excuse, who gets blamed at breakfast, final turn.
"""

import os

LIMIT = 160

CANDIDATES = [
    "I saw you eat the leftovers last night and I know it was you.",
    "Cold lasagna, 3 a.m., eaten with your fingers while whispering 'just one bite' — blame the cat at breakfast; I light this kitchen, not your conscience.",
    "Half a birthday cake at 3 a.m. and you told the dark it was 'for balance' — blame your brother at breakfast; I have lit worse confessions.",
    "You ate the cold pizza standing in my light, mumbling 'it would spoil anyway' — blame the dog tomorrow; I keep receipts in crumbs.",
    "3 a.m., leftover noodles straight from the tub, 'just checking the seasoning' — blame your roommate at breakfast; I watched you check twice.",
]

# Judge order: light's voice, named leftover, mumbled excuse, blame, turn.
LEFTOVER = ["cold lasagna", "birthday cake", "cold pizza", "leftover noodles"]
EXCUSE = ["just one bite", "for balance", "spoil anyway", "checking the seasoning"]
BLAME = ["blame the cat", "blame your brother", "blame the dog", "blame your roommate"]
TWIST = ["not your conscience", "worse confessions", "receipts in crumbs", "check twice"]


def score(text):
    low = text.lower()
    points = 0
    points += 6 * sum(w in low for w in LEFTOVER)
    points += 6 * sum(w in low for w in EXCUSE)
    points += 6 * sum(w in low for w in BLAME)
    points += 8 * sum(low.rstrip(".").endswith(w) for w in TWIST)
    points += 4 if "3 a.m." in low else 0
    points += 4 if "fingers" in low else 0
    if len(text) + 1 > LIMIT:
        points -= 1000
    points -= max(0, len(text) - 150) // 10
    return points


def main():
    for cand in CANDIDATES:
        print(f"{score(cand):4d}  {len(cand) + 1:3d} chars  {cand}")
    best = max(CANDIDATES, key=score)
    assert "\n" not in best, "gate: exactly one line"
    assert "lasagna" in best and "blame the cat" in best, "gate: leftover + blame"
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print("WINNER:", best)


if __name__ == "__main__":
    main()
