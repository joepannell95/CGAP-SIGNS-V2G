// Standby for the store loader (Jan 1 2027). Use when it is not known if the old loader tab is still open.
// Run in a Shopify admin Products tab after a27_shop_driver.js and yz_chain.js:  window.__stbyGo(i)   i = index of the file importing now.
// It only reads. When file i is all in, it gives the old tab 16 minutes to write "file done" to the shared log.
// If the old tab writes it, this one keeps watching. If not, the old tab is gone and this one drives from i+1 to 62.
window.__stby = { state: 'idle' };
window.__stbyGo = async i => {
  const W = ms => window.__wsleep(ms), log = () => JSON.parse(localStorage.getItem('cgap_a27_log') || '[]'), has = s => log().some(l => l.includes(s));
  const P = (s, ph) => { window.__stby = { state: s, i, phase: ph, beat: new Date().toISOString() } };
  for (;;) {
    if (window.__stbyStop) return P('stopped', '');
    const m = window.__a27Meta[i]; P('watching', m.f);
    let have = false; try { have = (await window.__a27Have(m.last)).every(Boolean) } catch (e) { }
    if (!have) { await W(120000); continue }
    let alive = false; for (let k = 0; k < 8 && !alive; k++) { P('file in, waiting for old tab', m.f + ' ' + k); await W(120000); alive = has('file done ' + m.f) || has('skip ' + m.f) }
    i++; if (i > 62) return P('all done', '');
    const n = window.__a27Meta[i];
    if (alive) { alive = false; for (let k = 0; k < 15 && !alive; k++) { P('old tab alive, waiting for next start', n.f + ' ' + k); alive = has('started ' + n.f) || has('skip ' + n.f); if (!alive) await W(120000) } }
    if (alive) continue;
    P('took over', n.f); window.__a27Log = log(); return window.__a27Drive(i, 62);
  }
};
'standby ready'
