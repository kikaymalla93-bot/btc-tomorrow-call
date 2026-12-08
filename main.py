"""BTC tomorrow price call entry.

Writes one two-sentence English BTC call for Dec 9, 2026 to
entry.txt in the output directory named by MAKEFUN_OUTPUT_DIR
(default /output).

Thesis and assumptions: the Dec 9 Fed hike of 25bp to 4.00-4.25%
is already priced after a brutal week (BTC down over 21%, spot
ETF outflows of $1.80B from Nov 30 to Dec 4). The leverage that
would amplify a hawkish surprise is already gone: open interest
on four major exchanges fell $3.65B on Dec 4-5 to $14.49B, the
lowest since Dec 2024, after a weekend low near $41,300. So the
event risk is skewed the other way: shorts crowded in ahead of
the decision must cover into thin offers once the priced hike
lands with no worse surprise, squeezing BTC up through $50,000.

Invalidation: any hourly close below $46,850 means sellers are
still in control and the squeeze thesis is dead; the call makes
no claim beyond Dec 9 and ignores the Dec 10 CPI print.
"""

import os

ENTRY = (
    "Tomorrow, Dec 9, BTC squeezes up 10% to close at $52,600, reclaiming "
    "$50,000 first: the Fed's priced 25bp hike to 4.00-4.25% leaves shorts "
    "crowded in after open interest fell to $14.49B, its lowest since Dec "
    "2024, covering into thin offers. The call is dead on any hourly close "
    "below $46,850."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
