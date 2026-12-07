"""Search for a card, then print what it sells for at each grade.

    python quickstart.py "charizard base set 4"
"""
import sys

import pokeinvest


def main():
    query = " ".join(sys.argv[1:]) or "charizard base set 4"
    cards = pokeinvest.search(query, limit=1)
    if not cards:
        sys.exit(f"No card matched {query!r}")
    card = cards[0]
    data = pokeinvest.prices(card["id"])

    print(f'{data["name"]} | {data["set_name"]} | {card["id"]}')
    print(data["page_url"])
    raw = data.get("ungraded")
    if raw:
        print(f'\n  {"Ungraded":<16} ${raw["median_usd"]:>10,.2f}   {raw["sales"]} sales in {raw["window_days"]} days')
    for g in data.get("graded", []):
        label = f'{g["grader"]} {g["grade"]}'
        print(f'  {label:<16} ${g["median_usd"]:>10,.2f}   {g["sales"]} sales in {g["window_days"]} days')
    print("\nPrices by PokeInvest: https://www.pokeinvest.io")


if __name__ == "__main__":
    try:
        main()
    except pokeinvest.ApiError as e:
        sys.exit(str(e))
