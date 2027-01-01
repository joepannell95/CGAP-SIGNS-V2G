// Jan 1 2027: runs the older-sign text corrections (fix-jan1/s493_canary.csv, then s493_main.csv, Overwrite ON, Publish OFF)
// through Shopify's product Import just before A27_Shopify_07.csv. After the 4-sign test it waits up to 30 min for window.__fxGo
// (true = run the rest, false = skip). State: window.__fx, localStorage cgap_s493 ('', 'canary', 'done').
// Load after a27_shop_driver.js and yz_chain.js.
{ const RAW = 'https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/fix-jan1/', S = window.__a27Sleep, L = window.__a27L;
  const P0 = window.__fxP0 || window.__a27Open; window.__fxP0 = P0; window.__fx = { st: 'armed' };
  const say = s => { window.__fx.st = s; L('[s493] ' + s); };
  window.__fxCheck = async rows => { let ok = 0; const miss = [];
    for (let i = 0; i < rows.length; i += 20) { const b = rows.slice(i, i + 20);
      const q = '{' + b.map((r, k) => `p${k}: product(handle: ${JSON.stringify(r.h)}) { descriptionHtml }`).join(' ') + '}';
      const j = await (await window.__a27T(fetch('https://cgapindustries.com/api/2026-10/graphql.json', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ query: q }) }), 90000)).json();
      b.forEach((r, k) => { const d = j.data && j.data['p' + k] && j.data['p' + k].descriptionHtml || ''; if (d.includes(r.has)) ok++; else miss.push(r.h); }); }
    return { ok, miss }; };
  window.__fxPhotos = async rows => { let has = 0, second = 0; const miss = [];
    for (let i = 0; i < rows.length; i += 30) { const b = rows.slice(i, i + 30);
      const q = '{' + b.map((r, k) => `p${k}: product(handle: ${JSON.stringify(r.h)}) { images(first: 20) { nodes { url } } }`).join(' ') + '}';
      const j = await (await window.__a27T(fetch('https://cgapindustries.com/api/2026-10/graphql.json', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ query: q }) }), 90000)).json();
      b.forEach((r, k) => { const u = (j.data && j.data['p' + k] && j.data['p' + k].images.nodes || []).map(n => n.url.includes(r.n)); if (u.some(Boolean)) has++; else miss.push(r.h); if (u[1]) second++; }); }
    return { has, second, miss }; };
  const open = async f => { let inp = window.__deep().find(e => e.tagName === 'INPUT' && e.type === 'file');
    if (!inp) { window.__a27Btn('Import')?.click(); for (let k = 0; k < 20 && !inp; k++) { await S(800); inp = window.__deep().find(e => e.tagName === 'INPUT' && e.type === 'file') } }
    if (!inp) throw 'no file input';
    const r0 = await window.__a27T(fetch(RAW + f, { cache: 'no-store' }), 180000); if (!r0.ok) throw 'csv fetch ' + r0.status;
    const dt = new DataTransfer(); dt.items.add(new File([await r0.blob()], f, { type: 'text/csv' }));
    inp.files = dt.files; inp.dispatchEvent(new Event('change', { bubbles: true })); inp.dispatchEvent(new Event('input', { bubbles: true })); await S(3000);
    const cb = window.__deep().filter(e => e.tagName === 'INPUT' && e.type === 'checkbox');
    const ov = cb.find(c => /Overwrite/i.test(c.closest('label')?.innerText || '')), pub = cb.find(c => /Publish new/i.test(c.closest('label')?.innerText || ''));
    if (!ov) throw 'no overwrite box'; if (!ov.checked) ov.click(); if (pub && pub.checked) pub.click(); await S(800);
    if (!ov.checked) throw 'overwrite not ticked';
    window.__a27Btn('Upload file')?.click();
    for (let k = 0; k < 60; k++) { await S(3000); const t = window.__spreview(); if (/approximately\s+[\d,]+/i.test(t) || /already in progress/i.test(t)) return t } return window.__spreview(); };
  const run = async (f, rows) => { window.__a27P('s493 opening ' + f); const pv = await open(f); if (/already in progress/i.test(pv)) throw 'import already in progress';
    const n = +((pv.match(/approximately\s+([\d,]+)/i) || [])[1] || '0').replace(/,/g, ''); if (n !== rows.length) throw 'preview ' + n + ' expected ' + rows.length + ': ' + pv.slice(0, 160);
    say('started ' + f + ' ' + (await window.__a27Go()).slice(0, 60));
    for (let k = 0; k < 90; k++) { window.__a27P('s493 importing ' + f + ' poll ' + k); await S(30000); try { const c = await window.__fxCheck(rows); window.__fx.c = c.ok + '/' + rows.length; if (!c.miss.length) { say('done ' + f + ' ' + window.__fx.c); await S(60000); return true } } catch (e) { } }
    say('timeout ' + f + ' ' + window.__fx.c); return false; };
  window.__a27Open = async m => { const at = localStorage.getItem('cgap_s493') || '';
    if (m.f === 'A27_Shopify_07.csv' && at !== 'done') {
      const M = await (await fetch(RAW + 's493_meta.json', { cache: 'no-store' })).json(); window.__fx.tries = (window.__fx.tries || 0) + 1;
      if (window.__fx.tries > 4) { say('gave up, going on'); localStorage.setItem('cgap_s493', 'done') }
      else { if (at !== 'canary') { if (await run('s493_canary.csv', M.canary)) localStorage.setItem('cgap_s493', 'canary') }
        say('waiting for go'); for (let k = 0; k < 180 && window.__fxGo === undefined; k++) { window.__a27P('s493 waiting for go ' + k); await S(10000) }
        if (window.__fxGo === true) await run('s493_main.csv', M.main); else say('skipped main'); localStorage.setItem('cgap_s493', 'done'); } }
    // Jan 1, 3:07 PM yes: own specs photo second on 570 older pages. First one test photo on the archived test product, then wait for __fxGo2.
    const a2 = localStorage.getItem('cgap_s570') || '';
    if (m.f === 'A27_Shopify_07.csv' && a2 !== 'done') { window.__fx.tries2 = (window.__fx.tries2 || 0) + 1;
      if (window.__fx.tries2 > 4) { say('photos: gave up, going on'); localStorage.setItem('cgap_s570', 'done') }
      else { const start = async (f, n) => { window.__a27P('s570 opening ' + f); const pv = await open(f); if (/already in progress/i.test(pv)) throw 'import already in progress'; const k = +((pv.match(/approximately\s+([\d,]+)/i) || [])[1] || '0').replace(/,/g, ''); if (k !== n) throw 'preview ' + k + ' expected ' + n + ': ' + pv.slice(0, 160); say('started ' + f + ' ' + (await window.__a27Go()).slice(0, 60)) };
        if (a2 !== 'test') { await start('s570_test.csv', 1); localStorage.setItem('cgap_s570', 'test') }
        say('photos: waiting for go2'); for (let k = 0; k < 240 && window.__fxGo2 === undefined; k++) { window.__a27P('s570 waiting for go2 ' + k); await S(10000) }
        if (window.__fxGo2 === true) { const R = await (await fetch(RAW + 's570_meta.json', { cache: 'no-store' })).json(); await start('s570_photos.csv', R.length);
          for (let k = 0; k < 120; k++) { window.__a27P('s570 importing photos poll ' + k); await S(30000); try { const c = await window.__fxPhotos(R); window.__fx.p = c.has + ' in, ' + c.second + ' second, of ' + R.length; if (c.has === R.length) { say('photos done ' + window.__fx.p); await S(60000); break } } catch (e) { } } }
        else say('photos skipped'); localStorage.setItem('cgap_s570', 'done'); } }
    return await P0(m); };
  'hook armed' }
