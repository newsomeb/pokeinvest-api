"""Is this card worth sending to PSA?

Uses the ungraded price, the PSA 9 and PSA 10 prices, and the share of graded
copies that came back a 10 (the gem rate). The gem rate covers every copy PSA
has ever graded of the card, so treat the answer as a rough guide.

    python worth_grading.py "umbreon vmax 215" --fee 25
"""
import argparse
import sys

import pokeinvest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("card", help='card name, e.g. "umbreon vmax 215", or an ID such as pi_4561')
    ap.add_argument("--fee", type=float, default=25.0, help="what grading one card costs you, shipping included")
    args = ap.parse_args()

    card_id = args.card
    if not card_id.startswith("pi_"):
        found = pokeinvest.search(args.card, limit=1)
        if not found:
            sys.exit(f"No card matched {args.card!r}")
        card_id = found[0]["id"]

    p = pokeinvest.prices(card_id)
    pop = pokeinvest.population(card_id)
    graded = {f'{g["grader"]} {g["grade"]}': g["median_usd"] for g in p.get("graded", [])}
    raw = (p.get("ungraded") or {}).get("median_usd")
    psa10, psa9 = graded.get("PSA 10"), graded.get("PSA 9")
    gem = pop.get("gem_rate_pct")

    print(f'{p["name"]} | {p["set_name"]}')
    if raw is None or psa10 is None or gem is None:
        sys.exit("Not enough sales or population on record to judge this card.")

    chance10 = gem / 100
    other = psa9 if psa9 is not None else raw          # a 9 if we know its price, else no better than raw
    expected = chance10 * psa10 + (1 - chance10) * other
    profit = expected - raw - args.fee

    print(f"  Ungraded        ${raw:,.2f}")
    print(f"  PSA 10          ${psa10:,.2f}")
    print(f"  PSA 9           " + (f"${psa9:,.2f}" if psa9 is not None else "no recent sales"))
    print(f"  Gem rate        {gem:.1f}% of {pop['population']['total']:,} graded")
    print(f"  Grading cost    ${args.fee:,.2f}")
    print(f"  Expected value  ${expected:,.2f} graded, against ${raw + args.fee:,.2f} all in")
    print(f"  {'Worth grading' if profit > 0 else 'Not worth grading'}: about ${profit:+,.2f} a card on average")
    print("\nPrices by PokeInvest: https://www.pokeinvest.io")


if __name__ == "__main__":
    try:
        main()
    except pokeinvest.ApiError as e:
        sys.exit(str(e))
