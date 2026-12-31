// Specs photo rollout, part 2: build and upload one Amazon feed per batch.
// Run in the Seller Central tab (https://sellercentral.amazon.com/listing/reports), signed in:
//   eval(await (await fetch('https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/sp2/specsend.js',{cache:'no-store'})).text()); await window.__specReady
// Then: window.__specAuto(['b027','b028'])   (one feed about every 70 seconds; Amazon allows 5 uploads per 5 minutes)
// Progress: window.__specState()   Results are also kept in localStorage 'cgap_spec_res'.
// Needs the browser's Cache Storage 'cgap-tmp': helpers.js (feed upload) and al1231_lite.tsv (the Dec 31 All Listings Report: sku, asin, price, qty, status).
window.__specReady = (async () => {
  const cache = await caches.open('cgap-tmp');
  if (typeof window.__upload !== 'function') (0, eval)(await (await cache.match('/cgap-tmp/helpers.js')).text());
  if (!window.__skuSet) {
    const lines = (await (await cache.match('/cgap-tmp/al1231_lite.tsv')).text()).split('\n'), m = new Map();
    for (const l of lines) { const p = l.split('\t'); if (p[0]) m.set(p[0], p[4] || ''); }
    window.__skuSet = m;
  }
  let saved = {}; try { saved = JSON.parse(localStorage.getItem('cgap_spec_res') || '{}'); } catch (e) {}
  window.__specRes = Object.assign(saved, window.__specRes || {});
  const keep = () => { try { localStorage.setItem('cgap_spec_res', JSON.stringify(window.__specRes)); } catch (e) {} };
  const RAW = 'https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/sp2/';
  const COL = [['Other Image URL', 'other_product_image_locator_2[marketplace_id=ATVPDKIKX0DER]#1.media_location']];

  // One batch: read its sign list, keep the signs that are Active on Amazon, upload the feed. Never sends a batch twice.
  window.__specSend = async function (b) {
    const name = 'Specs_V2_' + b + '.txt', now = () => new Date().toISOString();
    try {
      const have = await window.__feedlist(new RegExp('^' + name.replace('.', '\\.')));
      if (have && have.length) { window.__specRes[b] = Object.assign({}, window.__specRes[b], { state: 'sent', note: 'already on Amazon', feed: String(have[0]).slice(0, 80), at: now() }); keep(); return window.__specRes[b]; }
      window.__specRes[b] = { state: 'building', at: now() };
      const skus = await (await fetch(RAW + b + '/skus.json', { cache: 'no-store' })).json();
      const live = skus.filter((s) => window.__skuSet.get(s) === 'Active');
      const probe = await fetch(RAW + b + '/' + live[live.length - 1].toLowerCase() + '.png', { method: 'HEAD', cache: 'no-store' });
      if (!probe.ok) throw new Error('photo not on GitHub: ' + probe.status);
      const rows = live.map((s) => [s, 'SIGNAGE', 'partial_update', RAW + b + '/' + s.toLowerCase() + '.png']);
      const text = window.__mkfeed(await window.__hdrJ(), COL, rows);
      window.__specRes[b] = { state: 'uploading', total: skus.length, kept: live.length, at: now() }; keep();
      const r = await window.__upload(name, text);
      const ok = r && !r.err && Number(r.rows) === live.length;
      window.__specRes[b] = { state: ok ? 'sent' : 'check', total: skus.length, kept: live.length, rows: r && r.rows, status: JSON.stringify(r && (r.status || r.err || r.d) || '').slice(0, 160), at: now() }; keep();
    } catch (e) { window.__specRes[b] = { state: 'error', msg: String((e && e.message) || e).slice(0, 200), at: now() }; keep(); }
    return window.__specRes[b];
  };

  // Several batches, one after another. Stops at the first one that does not go through.
  window.__specAuto = async function (list, gapMs) {
    if (window.__specRun && window.__specRun.running) return 'already running';
    window.__specRun = { list, i: 0, running: true, started: new Date().toISOString() };
    try {
      for (let i = 0; i < list.length; i++) {
        window.__specRun.i = i;
        const was = window.__specRes[list[i]];
        if (was && was.state === 'sent') continue;
        const r = await window.__specSend(list[i]);
        if (r.state !== 'sent') { window.__specRun.stopped = list[i]; break; }
        if (r.note) continue; // nothing was uploaded, so no need to wait
        if (i < list.length - 1) await new Promise((ok) => setTimeout(ok, gapMs || 70000));
      }
    } finally { window.__specRun.running = false; window.__specRun.ended = new Date().toISOString(); }
    return window.__specRun;
  };

  window.__specState = () => {
    const r = window.__specRes, k = Object.keys(r).sort();
    return { run: window.__specRun || null, sent: k.filter((b) => r[b].state === 'sent').length, notSent: k.filter((b) => r[b].state !== 'sent').map((b) => b + ':' + r[b].state + ':' + (r[b].msg || r[b].status || '')), rows: k.reduce((s, b) => s + (r[b].kept || 0), 0), last: k[k.length - 1] };
  };
  return 'ready';
})();
