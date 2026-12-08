# PokeInvest Data API examples

Pokémon card prices from completed sales, PSA populations and price history, as JSON.

Every price is the median of real sales at that exact grade, with the number of sales behind it. A grade that has not sold is left out, never estimated.

269,000 graded prices across 41,000 cards, at PSA, CGC, BGS, TAG, ACE and SGC.

- Site: https://www.pokeinvest.io
- API docs: https://www.pokeinvest.io/data-api
- OpenAPI spec: https://www.pokeinvest.io/openapi.json

## Try it in 30 seconds

Ask what a card sells for. No key needed:

```bash
curl "https://www.pokeinvest.io/api/price?q=umbreon+vmax+215"
```

You get one sentence to quote, then every grade:

```text
Umbreon VMAX #215 (Evolving Skies): $1,777.50 ungraded (260 sales), PSA 10 $3,439 (26 sales),
PSA 9 $1,776 (5 sales), CGC 10 $2,475 (13 sales), ... Prices are from completed sales.
```

Add `&grade=PSA+9` to ask about one grade. This open address answers 30 times a day per address; for more, use a free key.

Search needs no key either:

```bash
curl "https://www.pokeinvest.io/api/search?q=charizard+base+set+4&limit=1"
```

```json
{
  "cards": [
    {
      "id": "pi_4561",
      "name": "Charizard #4",
      "set": "Base Set",
      "number": "4",
      "type": "card",
      "ungraded_usd": 350.0,
      "psa_10_usd": 35600.0,
      "psa_population": 109170,
      "page_url": "https://www.pokeinvest.io/card/base-set/charizard-4"
    }
  ]
}
```

The full endpoints work without a key too, 50 calls a day per address (prices, population, both histories and sales):

```bash
curl https://www.pokeinvest.io/api/prices/pi_4561
```

For more, get a free key (1,000 calls a month, no card needed):

```bash
curl -X POST https://www.pokeinvest.io/data-api/free -d email=you@example.com
```

Then send it with each call:

```bash
curl -H "X-API-Key: $POKEINVEST_API_KEY" https://www.pokeinvest.io/api/prices/pi_4561
```

A call made from a web page on another site (a browser fetch) always needs a key.

## Endpoints

| Endpoint | What you get |
|---|---|
| `GET /api/price?q=` | What a card sells for at every grade, in one call. No key, 30 a day. |
| `GET /api/search?q=` | Card IDs by name, set or number. Cards and sealed products. No key. |
| `GET /api/prices/{card}` | Ungraded price, a price per grade at PSA, CGC, BGS, TAG, ACE and SGC, and ungraded prices by condition. |
| `GET /api/population/{card}` | PSA population at every grade, and the gem rate. |
| `GET /api/price-history/{card}?grade=PSA+10` | The price per grade over time. |
| `GET /api/population-history/{card}` | PSA population over time. |
| `GET /api/sales/{card}?grade=PSA+10&days=90` | The completed sales behind a price, each with a link to the listing. |
| `POST /api/identify` | The card in a photo. See the [scanner API page](https://www.pokeinvest.io/pokemon-card-scanner-api). |

`{card}` is a PokeInvest ID (`pi_4561`) or a pokemontcg.io card ID (`base1-4`).

Send the key as the `X-API-Key` header or as `Authorization: Bearer <key>`.

## Examples

| Example | What it does |
|---|---|
| [`examples/python/quickstart.py`](examples/python/quickstart.py) | Search for a card and print its price at every grade. |
| [`examples/python/worth_grading.py`](examples/python/worth_grading.py) | Work out whether a card is worth sending to PSA. |
| [`examples/python/price_history_csv.py`](examples/python/price_history_csv.py) | Save a card's price history as a CSV file. |
| [`examples/javascript/quickstart.mjs`](examples/javascript/quickstart.mjs) | The quickstart for Node 18 or newer. |
| [`examples/google-sheets/Code.gs`](examples/google-sheets/Code.gs) | `=POKEINVEST_PRICE("pi_4561", "PSA 10")` in Google Sheets. |

The Python examples use only the standard library:

```bash
export POKEINVEST_API_KEY=your_key
cd examples/python
python quickstart.py "umbreon vmax 215"
python worth_grading.py "umbreon vmax 215" --fee 25
```

```text
Umbreon VMAX #215 | Pokemon Evolving Skies
  Ungraded        $1,777.50
  PSA 10          $3,439.00
  PSA 9           $1,776.00
  Gem rate        68.7% of 32,314 graded
  Grading cost    $25.00
  Expected value  $2,918.81 graded, against $1,802.50 all in
  Worth grading: about $+1,116.31 a card on average
```

## Use it inside Claude, ChatGPT or Cursor

PokeInvest runs an MCP server, so an assistant can look prices up itself. There is nothing to install. Add this URL as a connector:

```text
https://www.pokeinvest.io/mcp
```

- **Claude:** Settings → Connectors → Add custom connector → paste the URL.
- **Cursor:** Settings → MCP → Add server, type "streamable HTTP".
- **ChatGPT:** Settings → Connectors → Add (developer mode).

Tools: `search_cards`, `get_card_prices`, `get_population`, `get_price_history`, `get_population_history`, `get_sales`, `get_deals`, `identify_card_photo`.

300 tool calls a day without a key. Setup for each client and an example answer: https://www.pokeinvest.io/pokemon-card-mcp-server

## Moving off pokemontcg.io

pokemontcg.io goes offline on March 1, 2027. Its card IDs work here as they are (`/api/prices/base1-4`), so price lookups need no ID mapping. Card images are not part of this API. Details: https://www.pokeinvest.io/pokemontcg-io-alternative

## Plans

| Plan | Price | What it covers |
|---|---|---|
| Free | $0 | 1,000 calls a month on every endpoint. |
| API | $29 a month | 10,000 calls a month. |
| Files | $79 a month | The whole market as CSV, refreshed daily. |
| Licence | From $500 a month | Every grade for the whole market, the full history, no credit needed. |

You may show the prices to your own users on every plan, in a free or a paid product. On the free plan, the API and the files, show "Prices by PokeInvest" with a link to https://www.pokeinvest.io wherever the data appears. What each plan lets you show and store: https://www.pokeinvest.io/data/commercial-use

## Licence

The example code in this repository is MIT licensed. The data is covered by the plans above.
