// Jan 2 2027: puts the corrected signs back on the store, right after A27_10_w.csv. Load after a27_shop_driver.js, yz_chain.js and hide_hook.js.
// FixOn_01 to 04 = pages that exist (hidden), same address, Overwrite ON, photos replaced, Status active. FixNew_01 to 09 = new pages.
// Before FixOn_01 a 4-page test runs (FixOn_test4.csv), then it waits up to 3 hours for window.__fixGo (true = go on, false = stop the driver).
// State: window.__fixst, localStorage cgap_fix ('', 'test', 'go'). List grows from 63 to 76 files: run __a27Drive(i, 75).
{ const RF = 'https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/07b2b79d0210dae7ae0f1d63ee6957daef1e8959/shop/', S = window.__a27Sleep, L = window.__a27L, P1 = window.__fixP1 || window.__a27Open; window.__fixP1 = P1;
  const say = s => { window.__fixst = s; L('[fix] ' + s); };
  const open = async (raw, f) => { let inp = window.__deep().find(e => e.tagName === 'INPUT' && e.type === 'file');
    if (!inp) { window.__a27Btn('Import')?.click(); for (let k = 0; k < 20 && !inp; k++) { await S(800); inp = window.__deep().find(e => e.tagName === 'INPUT' && e.type === 'file') } }
    if (!inp) throw 'no file input'; const r0 = await window.__a27T(fetch(raw + f, { cache: 'no-store' }), 180000); if (!r0.ok) throw 'csv fetch ' + r0.status;
    const dt = new DataTransfer(); dt.items.add(new File([await r0.blob()], f, { type: 'text/csv' })); inp.files = dt.files; inp.dispatchEvent(new Event('change', { bubbles: true })); inp.dispatchEvent(new Event('input', { bubbles: true })); await S(3000);
    const cb = window.__deep().filter(e => e.tagName === 'INPUT' && e.type === 'checkbox'), ov = cb.find(c => /Overwrite/i.test(c.closest('label')?.innerText || '')), pub = cb.find(c => /Publish new/i.test(c.closest('label')?.innerText || ''));
    if (!ov) throw 'no overwrite box'; if (!ov.checked) ov.click(); if (pub && !pub.checked) pub.click(); await S(800); if (!ov.checked) throw 'overwrite not ticked'; window.__a27Btn('Upload file')?.click();
    for (let k = 0; k < 60; k++) { await S(3000); const t = window.__spreview(); if (/approximately\s+[\d,]+/i.test(t) || /already in progress/i.test(t)) { if (/already in progress/i.test(t)) throw 'import already in progress'; return t } } return window.__spreview(); };
  window.__fixT4 = async () => { const t = await (await fetch(RF + 'FixOn_test4.csv')).text(); return [...new Set(t.split('\n').slice(1).map(l => l.split(',')[0]).filter(h => /-812$/.test(h)))]; };
  if (!window.__a27Meta.some(m => m.f === 'FixOn_01.csv')) { const mf = await (await fetch(RF + 'meta.json', { cache: 'no-store' })).json(); mf.forEach(m => { m.raw = RF; m.over = /^FixOn/.test(m.f) }); window.__a27Meta.splice(11, 0, ...mf); }
  window.__a27Open = async m => { if (!m.over) return P1(m); let at = localStorage.getItem('cgap_fix') || '';
    if (m.f === 'FixOn_01.csv' && at !== 'go') { const hs = await window.__fixT4();
      if (!at) { const pv = await open(RF, 'FixOn_test4.csv'); if (!/approximately\s+4\b/i.test(pv)) throw 'test preview ' + pv.slice(0, 120); say('test started ' + (await window.__a27Go()).slice(0, 50));
        let ok = false; for (let k = 0; k < 40 && !ok; k++) { window.__a27P('fix test ' + k); await S(20000); ok = (await window.__a27Have(hs)).every(Boolean) } if (!ok) throw 'fix test not showing'; at = 'test'; localStorage.setItem('cgap_fix', at); }
      say('waiting for go'); for (let k = 0; k < 720 && window.__fixGo === undefined; k++) { window.__a27P('fix waiting for go ' + k); await S(15000) }
      if (window.__fixGo !== true) { window.__a27Stop = true; say('no go, stopped'); throw 'no go' } localStorage.setItem('cgap_fix', 'go'); say('go'); }
    return open(RF, m.f); };
  'fix hook armed, files ' + window.__a27Meta.length + ', next ' + window.__a27Meta[11].f + ', last ' + window.__a27Meta[75].f }
