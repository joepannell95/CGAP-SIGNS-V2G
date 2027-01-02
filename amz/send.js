// Corrected wording for the signs taken down Jan 2 2027. Run in the Seller Central tab after helpers.js and helpers2.js.
// __fix(n) builds file n of 7 and runs Amazon's file check only. __fix(n,true) sends it. Text and photos only: stock stays 0.
window.__fix = async (n, send) => {
  const R = await (await fetch('https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/fix2/amz/fix_' + n + '.json', { cache: 'no-store' })).json();
  const M = '[marketplace_id=ATVPDKIKX0DER]', L = M + '[language_tag=en_US]';
  const C = [['Item Name', 'item_name' + L + '#1.value']]; for (let i = 1; i <= 5; i++) C.push(['Bullet Point', 'bullet_point' + L + '#' + i + '.value']);
  C.push(['Product Description', 'product_description' + L + '#1.value'], ['Generic Keyword', 'generic_keyword' + L + '#1.value'], ['Main Image URL', 'main_product_image_locator' + M + '#1.media_location'], ['Other Image URL', 'other_product_image_locator_2' + M + '#1.media_location']);
  const rows = R.map(r => [r[0], 'SIGNAGE', 'partial_update', ...r.slice(1)]); if (rows.some(r => r.length !== 13 || r.some(v => !v || /[\t\n]/.test(v)))) return 'bad row';
  window.__H = null; const t = window.__mkfeed(await window.__hdrJ(), C, rows), name = 'Corrected_Wording_' + n + '_of_7.txt';
  if ((await window.__feedlist(new RegExp(name))).length) return 'already sent';
  if (!send) { const x = await window.__intro(name, t); return 'check only: rows ' + x.j.rowCount + ' of ' + rows.length + ' alerts ' + JSON.stringify(x.j.alerts || null).slice(0, 300); }
  return JSON.stringify(await window.__upload(name, t)); };
// __fixStock(n,skip): quantity 200, handling 2 for file n. Joseph said yes to putting them back on sale Jan 2 2027, 11:22 AM. skip = Set of SKUs whose new text or photos were refused.
window.__fixStock = async (n, skip) => {
  const R = await (await fetch('https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/fix2/amz/fix_' + n + '.json', { cache: 'no-store' })).json();
  const A = 'fulfillment_availability#1.', C = [['Fulfillment Channel Code (US)', A + 'fulfillment_channel_code'], ['Quantity (US)', A + 'quantity'], ['Handling Time (US)', A + 'lead_time_to_ship_max_days']];
  const rows = R.filter(r => !(skip && skip.has(r[0]))).map(r => [r[0], 'SIGNAGE', 'partial_update', 'DEFAULT', '200', '2']), name = 'Stock_Corrected_' + n + '_of_7.txt';
  if ((await window.__feedlist(new RegExp(name))).length) return 'already sent';
  window.__H = null; return rows.length + ' ' + JSON.stringify(await window.__upload(name, window.__mkfeed(await window.__hdrJ(), C, rows))); };
'fix ready'
