// A27 Shopify import driver (Dec 31 2026), adapted from CGAP-CAST mega-out/shopify_r33_driver.js (Nov 26 2026).
// Run in the Shopify admin products tab (https://admin.shopify.com/store/ppc1kf-c9/products):
//   eval(await (await fetch('https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/gen/a27_shop_driver.js',{cache:'no-store'})).text())
//   window.__a27Drive(0, 19)          // indexes are inclusive, 20 files of 6,000 signs (the last has 3,290)
//   window.__a27Drive(i, 19, true)    // after a reload, when file i is already importing
// One import at a time. For each file: waits until its last image answers on raw.githubusercontent, skips it if its last
// 3 handles are already live, opens the Import dialog (Overwrite OFF, Publish ON), checks the preview count is within 1%
// of the file's product count, clicks "Import products", then waits until the file's last 3 handles exist on the
// tokenless Storefront API. Stops on a preview mismatch, 6 errors in a row, a timeout, or window.__a27Stop = true.
// Progress: window.__a27 (phase, beat, file), localStorage cgap_a27_next (next file index), log in cgap_a27_log.
window.__a27Meta = [{"f":"A27_Shopify_01.csv","n":6000,"last":["warning-torsion-winder-moving-parts-sign-cgap-a005998-812","warning-torsion-winder-keep-hands-clear-sign-cgap-a005999-812","caution-torsion-winder-starts-automatically-sign-cgap-a006000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s001/cgap-a006000-812-spec.png"},{"f":"A27_Shopify_02.csv","n":6000,"last":["danger-rotomold-arm-rotating-parts-sign-cgap-a011998-812","danger-rotomold-arm-entanglement-hazard-sign-cgap-a011999-812","warning-rotomold-arm-moving-parts-sign-cgap-a012000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s002/cgap-a012000-812-spec.png"},{"f":"A27_Shopify_03.csv","n":6000,"last":["warning-backing-line-oven-burn-hazard-sign-cgap-a017998-812","caution-backing-line-oven-hot-do-not-touch-sign-cgap-a017999-812","warning-backing-line-oven-high-temperature-sign-cgap-a018000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s003/cgap-a018000-812-spec.png"},{"f":"A27_Shopify_04.csv","n":6000,"last":["safety-first-sander-line-area-eye-protection-required-sign-cgap-a023998-812","danger-sander-line-rotating-parts-sign-cgap-a023999-812","danger-sander-line-entanglement-hazard-sign-cgap-a024000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s003/cgap-a024000-812-spec.png"},{"f":"A27_Shopify_05.csv","n":6000,"last":["warning-cooling-tray-stirrer-moving-parts-sign-cgap-a029998-812","warning-cooling-tray-stirrer-keep-hands-clear-sign-cgap-a029999-812","caution-cooling-tray-stirrer-starts-automatically-sign-cgap-a030000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s004/cgap-a030000-812-spec.png"},{"f":"A27_Shopify_06.csv","n":6000,"last":["caution-field-bin-stack-do-not-exceed-rated-capacity-sign-cgap-a035998-812","warning-field-bin-stack-stand-clear-of-load-sign-cgap-a035999-812","caution-field-bin-stack-inspect-before-each-use-sign-cgap-a036000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s005/cgap-a036000-812-spec.png"},{"f":"A27_Shopify_07.csv","n":6000,"last":["warning-bulk-seed-tender-moving-parts-sign-cgap-a041998-812","warning-bulk-seed-tender-keep-hands-clear-sign-cgap-a041999-812","caution-bulk-seed-tender-starts-automatically-sign-cgap-a042000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s006/cgap-a042000-812-spec.png"},{"f":"A27_Shopify_08.csv","n":6000,"last":["caution-drag-slat-conveyor-starts-without-warning-sign-cgap-a047998-812","warning-drag-slat-conveyor-keep-hands-off-moving-belt-sign-cgap-a047999-812","caution-drag-slat-conveyor-use-crossover-sign-cgap-a048000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s006/cgap-a048000-812-spec.png"},{"f":"A27_Shopify_09.csv","n":6000,"last":["notice-fragrance-lab-authorized-personnel-only-sign-cgap-a053998-812","caution-fragrance-lab-ppe-required-beyond-this-point-sign-cgap-a053999-812","notice-fragrance-lab-keep-door-closed-sign-cgap-a054000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s007/cgap-a054000-812-spec.png"},{"f":"A27_Shopify_10.csv","n":6000,"last":["safety-first-compactor-wheel-zone-high-visibility-vest-required-sign-cgap-a059998-812","notice-compactor-wheel-zone-authorized-personnel-only-sign-cgap-a059999-812","warning-compactor-wheel-zone-moving-equipment-sign-cgap-a060000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s008/cgap-a060000-812-spec.png"},{"f":"A27_Shopify_11.csv","n":6000,"last":["warning-engine-hoist-bay-stand-clear-of-load-sign-cgap-a065998-812","caution-engine-hoist-bay-inspect-before-each-use-sign-cgap-a065999-812","warning-engine-hoist-bay-do-not-climb-sign-cgap-a066000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s009/cgap-a066000-812-spec.png"},{"f":"A27_Shopify_12.csv","n":6000,"last":["warning-basement-tunnel-test-atmosphere-before-entry-sign-cgap-a071998-812","caution-basement-tunnel-keep-cover-closed-sign-cgap-a071999-812","danger-basement-tunnel-do-not-climb-sit-or-ride-sign-cgap-a072000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s009/cgap-a072000-812-spec.png"},{"f":"A27_Shopify_13.csv","n":6000,"last":["danger-greens-roller-entanglement-hazard-sign-cgap-a077998-812","warning-greens-roller-moving-parts-sign-cgap-a077999-812","warning-greens-roller-keep-hands-clear-sign-cgap-a078000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s010/cgap-a078000-812-spec.png"},{"f":"A27_Shopify_14.csv","n":6000,"last":["warning-vine-trimmer-pedestrians-stay-clear-sign-cgap-a083998-812","warning-vine-trimmer-blind-spots-sign-cgap-a083999-812","caution-vine-trimmer-stand-clear-when-backing-sign-cgap-a084000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s011/cgap-a084000-812-spec.png"},{"f":"A27_Shopify_15.csv","n":6000,"last":["caution-soil-sort-belt-use-crossover-sign-cgap-a089998-812","warning-soil-sort-belt-pinch-points-sign-cgap-a089999-812","caution-soil-sort-belt-starts-without-warning-sign-cgap-a090000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s012/cgap-a090000-812-spec.png"},{"f":"A27_Shopify_16.csv","n":6000,"last":["safety-first-board-washer-area-heat-resistant-gloves-required-sign-cgap-a095998-812","notice-board-washer-report-all-injuries-sign-cgap-a095999-812","danger-board-washer-hot-surface-sign-cgap-a096000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s012/cgap-a096000-812-spec.png"},{"f":"A27_Shopify_17.csv","n":6000,"last":["warning-cold-planer-cut-hazard-sign-cgap-a101998-812","danger-cold-planer-keep-hands-clear-of-blade-sign-cgap-a101999-812","caution-cold-planer-blade-coasts-after-shutoff-sign-cgap-a102000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s013/cgap-a102000-812-spec.png"},{"f":"A27_Shopify_18.csv","n":6000,"last":["warning-flex-duct-rack-stand-clear-of-load-sign-cgap-a107998-812","caution-flex-duct-rack-inspect-before-each-use-sign-cgap-a107999-812","warning-flex-duct-rack-do-not-climb-sign-cgap-a108000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s014/cgap-a108000-812-spec.png"},{"f":"A27_Shopify_19.csv","n":6000,"last":["caution-spillway-chute-slippery-when-wet-sign-cgap-a113998-812","warning-spillway-chute-slip-hazard-sign-cgap-a113999-812","caution-spillway-chute-watch-your-step-sign-cgap-a114000-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s015/cgap-a114000-812-spec.png"},{"f":"A27_Shopify_20.csv","n":3290,"last":["caution-soils-oven-hot-do-not-touch-sign-cgap-a117288-812","warning-soils-oven-high-temperature-sign-cgap-a117289-812","caution-soils-oven-allow-to-cool-before-service-sign-cgap-a117290-812"],"img":"https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/s015/cgap-a117290-812-spec.png"}];
window.__a27Raw = 'https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/b246096ea4ccaccc4e09759efb1c201e1b45cdd0/shop/';
if (!window.__wsleep) { try { const w = new Worker(URL.createObjectURL(new Blob(['self.onmessage=e=>setTimeout(()=>postMessage(e.data.id),e.data.ms)'], {type: 'text/javascript'}))); const pend = new Map(); let seq = 0; w.onmessage = e => { const r = pend.get(e.data); pend.delete(e.data); r && r(); }; window.__wsleep = ms => new Promise(r => { const id = ++seq; pend.set(id, r); w.postMessage({id, ms}); }); } catch (e) { window.__wsleepErr = String(e); } }
window.__a27 = window.__a27 || { state: 'idle' };
window.__a27Sleep = ms => (window.__wsleep ? window.__wsleep(ms) : new Promise(r => setTimeout(r, ms))).then(() => { window.__a27.beat = new Date().toISOString(); });
window.__a27P = ph => { window.__a27.phase = ph; window.__a27.beat = new Date().toISOString(); };
window.__deep = () => { const a = []; const w = r => { for (const e of r.querySelectorAll('*')) { a.push(e); if (e.shadowRoot) w(e.shadowRoot) } }; w(document); return a };
window.__spreview = () => (document.querySelector('[role=dialog]')?.innerText || '').replace(/\s+/g, ' ').slice(0, 400);
window.__a27Log = JSON.parse(localStorage.getItem('cgap_a27_log') || '[]');
window.__a27L = m => { const s = new Date().toISOString().slice(5, 19) + 'Z ' + m; window.__a27Log.push(s); localStorage.setItem('cgap_a27_log', JSON.stringify(window.__a27Log.slice(-400))); console.log('[a27]', s); return s };
window.__a27T = (p, ms) => Promise.race([p, new Promise((_, rej) => setTimeout(() => rej('timeout'), ms))]);
window.__a27Have = async hs => {
  const q = '{' + hs.map((h, i) => `p${i}: product(handle: ${JSON.stringify(h)}) { id }`).join(' ') + '}';
  const r = await window.__a27T(fetch('https://cgapindustries.com/api/2026-10/graphql.json', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ query: q }) }), 90000);
  const j = await r.json(); return hs.map((h, i) => !!(j.data && j.data['p' + i]));
};
window.__a27ImgOk = async u => { try { const r = await window.__a27T(fetch(u, { method: 'HEAD', cache: 'no-store' }), 60000); return r.ok } catch (e) { return false } };
window.__a27Btn = s => window.__deep().find(e => /^(BUTTON|S-BUTTON)$/i.test(e.tagName) && (e.innerText || e.textContent || '').trim() === s);
window.__a27Open = async m => {
  const S = window.__a27Sleep;
  let inp = window.__deep().find(e => e.tagName === 'INPUT' && e.type === 'file');
  if (!inp) { window.__a27Btn('Import')?.click(); for (let k = 0; k < 20 && !inp; k++) { await S(800); inp = window.__deep().find(e => e.tagName === 'INPUT' && e.type === 'file') } }
  if (!inp) throw 'no file input';
  const r0 = await window.__a27T(fetch(window.__a27Raw + m.f, { cache: 'no-store' }), 180000); if (!r0.ok) throw 'csv fetch ' + r0.status;
  const dt = new DataTransfer(); dt.items.add(new File([await r0.blob()], m.f, { type: 'text/csv' }));
  inp.files = dt.files; inp.dispatchEvent(new Event('change', { bubbles: true })); inp.dispatchEvent(new Event('input', { bubbles: true }));
  await S(3000);
  const cb = window.__deep().filter(e => e.tagName === 'INPUT' && e.type === 'checkbox');
  const ov = cb.find(c => /Overwrite/i.test(c.closest('label')?.innerText || '')), pub = cb.find(c => /Publish new/i.test(c.closest('label')?.innerText || ''));
  if (ov && ov.checked) ov.click(); if (pub && !pub.checked) pub.click();
  window.__a27Btn('Upload file')?.click();
  for (let k = 0; k < 60; k++) { await S(3000); const t = window.__spreview(); if (/approximately\s+[\d,]+/i.test(t)) return t }
  return window.__spreview();
};
window.__a27Go = async () => { const b = window.__deep().filter(e => /^(BUTTON|S-BUTTON)$/i.test(e.tagName) && /^Import products$/.test((e.innerText || e.textContent || '').trim())); b[b.length - 1]?.click(); await window.__a27Sleep(5000); return window.__spreview() };
window.__a27Wait = async m => {  // wait for the running file's last 3 handles; polls every 2 min
  const max = Math.max(90, Math.ceil(m.n / 20));
  for (let k = 0; k < max; k++) {
    if (window.__a27Stop) return 'stopped';
    window.__a27P('importing ' + m.f + ' poll ' + k);
    await window.__a27Sleep(120000);
    try { const h = await window.__a27Have(m.last); if (h.every(Boolean)) return 'done' } catch (e) { }
  }
  return 'timeout';
};
window.__a27Drive = async (i0, i1, alreadyRunning) => {
  if (window.__a27.state === 'running') return 'already running';
  window.__a27.state = 'running'; window.__a27Stop = false; const L = window.__a27L, S = window.__a27Sleep; let errs = 0;
  L(`driver start ${i0}..${i1}${alreadyRunning ? ' (file ' + i0 + ' already importing)' : ''}`);
  try {
    for (let i = i0; i <= i1; i++) {
      const m = window.__a27Meta[i]; window.__a27.file = m.f;
      if (!(alreadyRunning && i === i0)) {
        let ok = false;
        for (let k = 0; k < 144 && !ok; k++) { if (window.__a27Stop) return L('stopped'); window.__a27P('checking images ' + m.f); ok = await window.__a27ImgOk(m.img); if (!ok) { if (k % 6 === 0) L(`waiting for images of ${m.f}`); await S(300000) } }
        if (!ok) return L(`STOP: images never appeared for ${m.f}`);
        const have = await window.__a27Have(m.last).catch(() => [false]);
        if (have.every(Boolean)) { L(`skip ${m.f}: last handles already live`); localStorage.setItem('cgap_a27_next', String(i + 1)); continue }
        let pv;
        try { window.__a27P('opening ' + m.f); pv = await window.__a27Open(m) } catch (e) {
          errs++; L(`open ${m.f} failed (${errs}): ${e}`); if (errs >= 6) return L('STOP: 6 open errors in a row');
          try { window.__a27Btn('Cancel')?.click() } catch (e2) { } await S(300000); i--; continue;
        }
        const n = +((pv.match(/approximately\s+([\d,]+)/i) || [])[1] || '0').replace(/,/g, '');
        if (!n || Math.abs(n - m.n) > m.n * 0.01) return L(`STOP: preview mismatch ${m.f} expected ${m.n}: ${pv.slice(0, 200)}`);
        const after = await window.__a27Go(); errs = 0;
        L(`started ${m.f} (preview ${n}) ${after.slice(0, 80)}`);
      }
      const w = await window.__a27Wait(m);
      if (w !== 'done') return L(`STOP: ${m.f} ${w}`);
      L(`file done ${m.f}`); localStorage.setItem('cgap_a27_next', String(i + 1));
      await S(90000);
    }
    L('all done'); return 'all done';
  } catch (e) { return L('STOP: error ' + e) } finally { window.__a27.state = 'idle'; window.__a27P('stopped'); }
};
'a27 driver loaded: ' + window.__a27Meta.length + ' files'
