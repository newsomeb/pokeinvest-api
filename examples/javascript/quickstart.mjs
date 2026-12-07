// Search for a card, then print what it sells for at each grade. Node 18 or newer.
//
//   POKEINVEST_API_KEY=... node quickstart.mjs "charizard base set 4"
//
// A free key: https://www.pokeinvest.io/data-api/free

const BASE = "https://www.pokeinvest.io";
const key = process.env.POKEINVEST_API_KEY;
const query = process.argv.slice(2).join(" ") || "charizard base set 4";

async function get(path, withKey = true) {
  const res = await fetch(BASE + path, { headers: withKey ? { "X-API-Key": key } : {} });
  const body = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(`${res.status}: ${body.error || res.statusText}`);
  return body;
}

if (!key) {
  console.error("Set POKEINVEST_API_KEY. A free key: https://www.pokeinvest.io/data-api/free");
  process.exit(1);
}

const { cards } = await get(`/api/search?q=${encodeURIComponent(query)}&limit=1`, false); // search needs no key
if (!cards.length) {
  console.error(`No card matched "${query}"`);
  process.exit(1);
}
const data = await get(`/api/prices/${cards[0].id}`);
const usd = (n) => "$" + n.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });

console.log(`${data.name} | ${data.set_name} | ${cards[0].id}`);
console.log(data.page_url + "\n");
if (data.ungraded) {
  console.log(`  ${"Ungraded".padEnd(16)} ${usd(data.ungraded.median_usd).padStart(12)}   ${data.ungraded.sales} sales in ${data.ungraded.window_days} days`);
}
for (const g of data.graded || []) {
  console.log(`  ${(g.grader + " " + g.grade).padEnd(16)} ${usd(g.median_usd).padStart(12)}   ${g.sales} sales in ${g.window_days} days`);
}
console.log("\nPrices by PokeInvest: https://www.pokeinvest.io");
