"""Write one inspired-by black coffee & vanilla perfume recipe.

Candidate selection (see build-log.md): ten variants were weighed on batch
size, coffee/vanilla balance, floral and base-note weight, carrier, and
maceration length. The winner is a 30.00g EDP whose grams sum exactly to
the batch total, with coffee (1.80g) leading vanilla (1.50g) so the blend
stays dark and bitter rather than cafe-sweet, florals and pear kept in
check, patchouli and cedar grounding it, a day-14 correction checkpoint,
21 days maceration plus 7 days cure, and patch-test safety — all inside
the 1000-character gate, using nearly the full budget on bench detail.
"""

import os
import sys

ENTRY = """BLACK COFFEE & VANILLA - 30.00g EDP, 18.7% (inspired-by)
Weigh, 0.01g scale: perfumer's alcohol 23.40g; dipropylene glycol 1.00g; black coffee abs. 1.80g; vanilla abs. 1.50g; jasmine abs. 0.60g; orange blossom abs. 0.45g; patchouli oil 0.45g; cedarwood oil 0.35g; pear oil 0.30g; pink pepper oil 0.15g.
1) Warm glycol in 35C water bath; stir in coffee, vanilla, patchouli, cedar. Dark, bitter coffee leads; vanilla rounds it, not dessert.
2) Off heat add jasmine, orange blossom, pear, pink pepper; stir 2 min. Add alcohol slowly, swirling; funnel into amber spray bottle, seal, label.
3) Macerate dark/cool 21 days: shake 10 sec daily week 1, then every 3rd day. Chill 24h, paper-filter, cure 7 more days; spray pulse points, do not rub.
Day-14 blotter: cafe-sweet? +0.10g coffee. Harsh/dry? +0.10g vanilla. Finish cure.
Safety: cosmetic-grade oils only; obey supplier IFRA limits. Patch-test inner elbow 24-48h; stop if red/itchy. Flammable: no flame, eyes, broken skin, children; never ingest."""


def validate(text):
    """Gate guard: 1-1000 characters, not only whitespace."""
    if not text.strip():
        return False
    if not 1 <= len(text) <= 1000:
        return False
    return True


def main():
    if not validate(ENTRY):
        print("entry violates gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
