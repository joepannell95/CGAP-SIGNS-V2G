// Order of the store import from Dec 31 2026, 11:46 PM Central. Run in the Shopify admin Products tab after a27_shop_driver.js.
// List of 63 files: A27 01-03, YZ 01, A27 04-20, YZ 02-43. Index = position in that list (0 to 62).
// After a reload: load a27_shop_driver.js, run this, then window.__a27Drive(i, 62, true) where i is the file that is importing
// (or without true to start file i). localStorage cgap_a27_next holds the next index.
const YR = 'https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/257bcc6603975c2de053f51120567e0b22985355/';
const ym = await (await fetch(YR + 'meta.json', { cache: 'no-store' })).json(); ym.forEach(m => m.raw = YR);
const A = window.__a27Meta.slice(0, 20), AR = window.__a27Raw; A.forEach(m => m.raw = AR);
window.__a27Meta = [...A.slice(0, 3), ym[0], ...A.slice(3), ...ym.slice(1)];
// Jan 1 2027: YZ file 01 carries 3 more signs in front (Fertilizer Storage, Battery Energy Storage Container, Asbestos Abatement Area).
Object.assign(window.__a27Meta[3], { f: "YZ_Shopify_01_plus3.csv", n: 6003, raw: "https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/fix-jan1/" });
// Jan 1 2027: A27 file 06 (index 6) carries 34 more signs in front (snow-hidden hazards and the bed rail and lead hold signs).
Object.assign(window.__a27Meta[6], { f: "A27_Shopify_06_plus34.csv", n: 6034, raw: "https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/fix-jan1/" });
// Jan 1 2027, 10:30 PM: A27 file 09 carries the 32 water and wastewater kits in front (as drafts, photos attached afterwards).
Object.assign(window.__a27Meta.find(m => m.f === "A27_Shopify_09.csv"), { f: "A27_Shopify_09_plus32.csv", n: 6032, raw: "https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/fix-jan1/" });
// Jan 2 2027, 12:00 AM: files 9 to 62 now come from shop-w/ (signs whose hazard and instruction do not match are held back, see rules/rules.py on this branch).
const RW = 'https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/1a6e4cdc3dc09e888af99ded180ba0f979461a35/shop-w/';
const mw = await (await fetch(RW + 'meta.json', { cache: 'no-store' })).json(); mw.forEach((m, k) => { window.__a27Meta[9 + k] = { ...m, raw: RW }; });
const prev = window.__a27Open; window.__a27Open = async m => { if (m.raw) window.__a27Raw = m.raw; const t = await prev(m); if (/already in progress/i.test(t)) throw 'import already in progress'; return t };
// Jan 2 2027, 11:30 AM: gen/fix_hook.js (load after this and hide_hook.js) adds the 13 corrected-sign files after A27_10_w, so the list is 76 long and the last index is 75.
'list ready: ' + window.__a27Meta.length
