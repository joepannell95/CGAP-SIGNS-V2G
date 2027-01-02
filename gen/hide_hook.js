// Jan 2 2027: sets flagged signs to DRAFT on the store through Shopify's own product Import (columns Handle, Title, Status, Overwrite ON, Publish OFF).
// Runs before A27_10_w.csv. List: Cache Storage cgap-tmp /cgap-tmp/hide_list.json = [[sku, handle, current title], ...] (signs found live on the store).
// Order: 4-sign test, then it waits up to 90 min for window.__hdGo (true = go on, false = skip), then the rest in files of 4,700.
// State: window.__hd, localStorage cgap_hide ('', 'canary', 'part N', 'done'). Load after a27_shop_driver.js and yz_chain.js, before __a27Drive.
{ const S = window.__a27Sleep, L = window.__a27L, P0 = window.__hdP0 || window.__a27Open; window.__hdP0 = P0; window.__hd = { st: 'armed' };
  const say = s => { window.__hd.st = s; L('[hide] ' + s); }, q = s => '"' + String(s).replace(/"/g, '""') + '"';
  const list = async () => JSON.parse(await (await (await caches.open('cgap-tmp')).match('/cgap-tmp/hide_list.json')).text());
  const left = async rows => { let n = 0; for (let i = 0; i < rows.length; i += 50) { const h = await window.__a27Have(rows.slice(i, i + 50).map(r => r[1])); n += h.filter(Boolean).length; } return n; };
  window.__hdLeft = async () => left(await list());
  const open = async (f, rows) => { let inp = window.__deep().find(e => e.tagName === 'INPUT' && e.type === 'file');
    if (!inp) { window.__a27Btn('Import')?.click(); for (let k = 0; k < 20 && !inp; k++) { await S(800); inp = window.__deep().find(e => e.tagName === 'INPUT' && e.type === 'file') } }
    if (!inp) throw 'no file input';
    const csv = 'Handle,Title,Status\n' + rows.map(r => q(r[1]) + ',' + q(r[2]) + ',draft').join('\n') + '\n';
    const dt = new DataTransfer(); dt.items.add(new File([csv], f, { type: 'text/csv' }));
    inp.files = dt.files; inp.dispatchEvent(new Event('change', { bubbles: true })); inp.dispatchEvent(new Event('input', { bubbles: true })); await S(3000);
    const cb = window.__deep().filter(e => e.tagName === 'INPUT' && e.type === 'checkbox');
    const ov = cb.find(c => /Overwrite/i.test(c.closest('label')?.innerText || '')), pub = cb.find(c => /Publish new/i.test(c.closest('label')?.innerText || ''));
    if (!ov) throw 'no overwrite box'; if (!ov.checked) ov.click(); if (pub && pub.checked) pub.click(); await S(800); if (!ov.checked) throw 'overwrite not ticked';
    window.__a27Btn('Upload file')?.click();
    for (let k = 0; k < 60; k++) { await S(3000); const t = window.__spreview(); if (/approximately\s+[\d,]+/i.test(t) || /already in progress/i.test(t)) return t } return window.__spreview(); };
  const run = async (f, rows) => { window.__a27P('hide opening ' + f); const pv = await open(f, rows); if (/already in progress/i.test(pv)) throw 'import already in progress';
    const n = +((pv.match(/approximately\s+([\d,]+)/i) || [])[1] || '0').replace(/,/g, ''); if (!n || Math.abs(n - rows.length) > rows.length * 0.01) throw 'preview ' + n + ' expected ' + rows.length + ': ' + pv.slice(0, 160);
    say('started ' + f + ' ' + (await window.__a27Go()).slice(0, 60)); const tail = rows.slice(-40);
    for (let k = 0; k < 400; k++) { window.__a27P('hide importing ' + f + ' poll ' + k); await S(45000); try { if (!(await left(tail))) { const c = await left(rows); window.__hd.c = c; if (c <= rows.length * 0.002) { say('done ' + f + ', still showing ' + c); await S(60000); return true } } } catch (e) { } }
    say('timeout ' + f); return false; };
  window.__a27Open = async m => { let at = localStorage.getItem('cgap_hide') || '';
    if (m.f === 'A27_10_w.csv' && at !== 'done') { const all = await list(), test = all.slice(0, 4), rest = all.slice(4), N = 4700;
      if (!at) { if (!await run('hide_test_4.csv', test)) throw 'hide test did not finish'; at = 'canary'; localStorage.setItem('cgap_hide', at); }
      if (at === 'canary') { say('waiting for go'); for (let k = 0; k < 360 && window.__hdGo === undefined; k++) { window.__a27P('hide waiting for go ' + k); await S(15000); }
        if (window.__hdGo !== true) { say('no go, going on with the store files'); return P0(m) } at = 'part 0'; localStorage.setItem('cgap_hide', at); }
      for (let p = +at.split(' ')[1]; p * N < rest.length; p++) { if (!await run('hide_part_' + (p + 1) + '.csv', rest.slice(p * N, (p + 1) * N))) throw 'hide part ' + (p + 1) + ' did not finish'; localStorage.setItem('cgap_hide', 'part ' + (p + 1)); }
      localStorage.setItem('cgap_hide', 'done'); say('all done'); }
    return P0(m); };
  'hide hook armed' }
