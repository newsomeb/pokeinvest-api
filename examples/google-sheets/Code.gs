/**
 * PokeInvest prices in Google Sheets.
 *
 * Setup: Extensions > Apps Script, paste this file, then Project Settings >
 * Script properties > add POKEINVEST_API_KEY with your key
 * (free key: https://www.pokeinvest.io/data-api/free).
 *
 *   =POKEINVEST_ID("charizard base set 4")      -> pi_4561
 *   =POKEINVEST_PRICE("pi_4561")                -> ungraded price
 *   =POKEINVEST_PRICE("pi_4561", "PSA 10")      -> PSA 10 price
 *   =POKEINVEST_POP("pi_4561", 10)              -> PSA 10 population
 *
 * Each price or population cell is one API call, cached for six hours.
 */
var BASE = 'https://www.pokeinvest.io';

function fetchJson_(path, withKey) {
  var cache = CacheService.getScriptCache();
  var hit = cache.get(path);
  if (hit) return JSON.parse(hit);
  var options = { muteHttpExceptions: true, headers: {} };
  if (withKey) {
    var key = PropertiesService.getScriptProperties().getProperty('POKEINVEST_API_KEY');
    if (!key) throw new Error('Add POKEINVEST_API_KEY under Project Settings > Script properties');
    options.headers['X-API-Key'] = key;
  }
  var res = UrlFetchApp.fetch(BASE + path, options);
  var body = JSON.parse(res.getContentText() || '{}');
  if (res.getResponseCode() !== 200) throw new Error(body.error || ('HTTP ' + res.getResponseCode()));
  var text = JSON.stringify(body);
  if (text.length < 95000) cache.put(path, text, 21600);   // the cache holds 100 KB per entry
  return body;
}

/**
 * The PokeInvest ID of the best match for a card name.
 * @param {string} query Card name, optionally with set and number
 * @customfunction
 */
function POKEINVEST_ID(query) {
  var cards = fetchJson_('/api/search?q=' + encodeURIComponent(query) + '&limit=1', false).cards;
  return cards.length ? cards[0].id : 'no match';
}

/**
 * What a card sells for: the median of completed sales.
 * @param {string} card A PokeInvest ID such as pi_4561
 * @param {string} grade Optional, e.g. "PSA 10" or "CGC 9.5". Leave empty for ungraded.
 * @customfunction
 */
function POKEINVEST_PRICE(card, grade) {
  var data = fetchJson_('/api/prices/' + encodeURIComponent(card), true);
  if (!grade) return data.ungraded ? data.ungraded.median_usd : '';
  var want = String(grade).trim().toUpperCase();
  for (var i = 0; i < (data.graded || []).length; i++) {
    var g = data.graded[i];
    if ((g.grader + ' ' + g.grade).toUpperCase() === want) return g.median_usd;
  }
  return '';
}

/**
 * PSA population of a card at one grade, or the total when no grade is given.
 * @param {string} card A PokeInvest ID such as pi_4561
 * @param {number} grade Optional PSA grade, 1 to 10
 * @customfunction
 */
function POKEINVEST_POP(card, grade) {
  var pop = fetchJson_('/api/population/' + encodeURIComponent(card), true).population || {};
  var value = grade ? pop['psa_' + String(grade).replace('.', '_')] : pop.total;
  return value === undefined ? '' : value;
}
