// Jan 2 2027: ties the 63 best seller singles (Pack of 1) and their 315 packs to the parents CGAP-PK-<ASIN>.
// Run in the Seller Central tab after helpers.js, ONLY when Packs_Best_Parents_63_Amazon.xlsm (batch 60532020820) is finished and all 63 parents are in.
// Sends one partial update file of 378 rows. Changes only the family link and the item count, nothing else.
window.__attach63 = async (send) => {
  const L = await (await fetch('https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/packs/amz63.json', { cache: 'no-store' })).json();
  const M = '[marketplace_id=ATVPDKIKX0DER]#1';
  const COL = [['Parentage Level', 'parentage_level' + M + '.value'], ['Parent SKU', 'child_parent_sku_relationship' + M + '.parent_sku'], ['Variation Theme Name', 'variation_theme#1.name'], ['Number of Items', 'number_of_items' + M + '.value']];
  const rows = []; for (const x of L) { const p = 'CGAP-PK-' + x.asin; rows.push([x.sku, 'SIGNAGE', 'partial_update', 'child', p, 'NUMBER_OF_ITEMS', '1']); for (const n of [2, 5, 10, 50, 100]) rows.push([x.asin + '-' + n + 'PK', 'SIGNAGE', 'partial_update', 'child', p, 'NUMBER_OF_ITEMS', String(n)]); }
  const t = window.__mkfeed(await window.__hdrJ(), COL, rows); if (!send) return rows.length + ' rows ready';
  return await window.__upload('Attach_Best_Sellers_63.txt', t); };
'attach63 ready'
