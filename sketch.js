// Strichfiguren-Skizzen für Übungen: zwei Posen (A/B), weich animiert.
// Pose: [x, y, b, l1t, l1s, l2t, l2s, a1u, a1f, a2u, a2f, h, lift, ft, f]
// Winkel in Grad: 0 = nach unten, 90 = nach rechts (Blickrichtung), 180 = nach oben, -90 = nach links.
// b = Rumpf (Hüfte → Hals), l = Bein (Oberschenkel, Unterschenkel), a = Arm (Ober-, Unterarm)
// 1 = nahe Seite (dunkel), 2 = ferne Seite (hell). h = Kopf vor/zurück, lift = abheben, ft = Fußwinkel, f = Frontansicht
(function () {
  const L = { T: 34, HD: 7, UA: 19, FA: 17, TH: 25, SH: 24, FOOT: 6, G: 128, BAR: 10 };
  const dir = a => { const r = a * Math.PI / 180; return [Math.sin(r), Math.cos(r)]; };
  const add = (p, a, len) => { const d = dir(a); return [p[0] + d[0] * len, p[1] + d[1] * len]; };
  const lerp = (A, B, t) => A.map((v, i) => v + ((B[i] ?? 0) - v) * t);

  function solve(p, an) {
    const [x, y, b, l1t, l1s, l2t, l2s, a1u, a1f, a2u, a2f, h = 0, lift = 0, ft = 0, f = 0] = p;
    const front = f > 0.5;
    const hip = [x, y], neck = add(hip, b, L.T), d = dir(b), perp = [-d[1], d[0]];
    const head = [neck[0] + d[0] * (L.HD + 3) + perp[0] * h, neck[1] + d[1] * (L.HD + 3) + perp[1] * h];
    const so = front ? 9 : 0, ho = front ? 5 : 0;
    const sh1 = [neck[0] + so, neck[1]], sh2 = [neck[0] - so, neck[1]];
    const hp1 = [hip[0] + ho, hip[1]], hp2 = [hip[0] - ho, hip[1]];
    const k1 = add(hp1, l1t, L.TH), f1 = add(k1, l1s, L.SH), k2 = add(hp2, l2t, L.TH), f2 = add(k2, l2s, L.SH);
    const e1 = add(sh1, a1u, L.UA), w1 = add(e1, a1f, L.FA), e2 = add(sh2, a2u, L.UA), w2 = add(e2, a2f, L.FA);
    const t1 = front ? f1 : add(f1, l1s + 90 + ft, L.FOOT), t2 = front ? f2 : add(f2, l2s + 90 + ft, L.FOOT);
    const J = { hip, neck, head, sh1, sh2, hp1, hp2, k1, f1, k2, f2, e1, w1, e2, w2, t1, t2 };
    let dy = 0;
    if (an === 'bar') dy = L.BAR + 2 - Math.min(w1[1], w2[1]);
    else if (an !== 'none') {
      const g = typeof an === 'number' ? an : L.G;
      let m = head[1] + L.HD;
      for (const k of ['f1', 'f2', 't1', 't2', 'w1', 'w2', 'k1', 'k2', 'hip', 'neck', 'e1', 'e2']) m = Math.max(m, J[k][1]);
      dy = g - m - lift;
    }
    for (const k in J) J[k] = [J[k][0], J[k][1] + dy];
    J.front = front;
    return J;
  }

  const kbell = w => `<path class="sk-kbh" d="M${(w[0] - 3.5).toFixed(1)} ${(w[1] + 3.5).toFixed(1)} Q${w[0].toFixed(1)} ${(w[1] - 3.5).toFixed(1)} ${(w[0] + 3.5).toFixed(1)} ${(w[1] + 3.5).toFixed(1)}"/><circle class="sk-kb" cx="${w[0].toFixed(1)}" cy="${(w[1] + 8).toFixed(1)}" r="6"/>`;
  const ln = (a, b, cls) => `<line class="${cls}" x1="${a[0].toFixed(1)}" y1="${a[1].toFixed(1)}" x2="${b[0].toFixed(1)}" y2="${b[1].toFixed(1)}"/>`;
  const poly = (pts, cls) => `<polyline class="${cls}" points="${pts.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}"/>`;

  // Abläufe (anim.S = Posenliste): t läuft 0–1 einmal durch alle Posen, in jeder Pose kurz stehen bleiben
  function flowPose(S, t) {
    const q = (t % 1) * S.length, i = Math.floor(q), u = Math.max(0, (q - i - 0.25) / 0.75);
    return lerp(S[i], S[(i + 1) % S.length], u * u * (3 - 2 * u));
  }
  function inner(anim, t) {
    const J = solve(anim.S ? flowPose(anim.S, t) : lerp(anim.A, anim.B || anim.A, t), anim.an || 'g');
    let s = `<line class="sk-floor" x1="0" y1="${L.G}" x2="200" y2="${L.G}"/>`;
    for (const p of anim.p || []) {
      if (p === 'bar') s += `<line class="sk-prop" x1="45" y1="${L.BAR}" x2="155" y2="${L.BAR}"/><line class="sk-prop thin" x1="50" y1="${L.BAR}" x2="50" y2="${L.G}"/><line class="sk-prop thin" x1="150" y1="${L.BAR}" x2="150" y2="${L.G}"/>`;
      else if (p === 'db') s += `<circle class="sk-db" cx="${J.w1[0]}" cy="${J.w1[1]}" r="4.5"/>` + (J.front ? `<circle class="sk-db" cx="${J.w2[0]}" cy="${J.w2[1]}" r="4.5"/>` : '');
      else if (p === 'band') s += ln(J.w1, J.w2, 'sk-band');
      else if (p.trx != null) s += ln([p.trx, 0], J.w1, 'sk-strap') + ln([p.trx, 0], J.w2, 'sk-strap') + `<circle class="sk-prop-f" cx="${p.trx}" cy="2" r="3"/>`;
      else if (p.trxf != null) s += ln([p.trxf, 0], J.t1, 'sk-strap') + ln([p.trxf, 0], J.t2, 'sk-strap') + `<circle class="sk-prop-f" cx="${p.trxf}" cy="2" r="3"/>`;
      else if (p.cable) s += `<line class="sk-prop" x1="${p.cable[0]}" y1="10" x2="${p.cable[0]}" y2="${L.G}"/>` + ln(p.cable, J.w1, 'sk-band');
      else if (p.tband) s += `<circle class="sk-prop-f" cx="${p.tband[0]}" cy="${p.tband[1]}" r="3"/>` + ln(p.tband, J.w1, 'sk-band') + (p.both ? ln(p.tband, J.w2, 'sk-band') : '');
      else if (p.loop) s += ln(J.k1, J.k2, 'sk-band');
      else if (p.wall != null) s += `<line class="sk-prop" x1="${p.wall}" y1="8" x2="${p.wall}" y2="${L.G}"/>`;
      else if (p.r) s += `<rect class="sk-prop-f" x="${p.r[0]}" y="${p.r[1]}" width="${p.r[2]}" height="${p.r[3]}" rx="3"/>`;
      else if (p.c) s += `<circle class="sk-prop" cx="${p.c[0]}" cy="${p.c[1]}" r="${p.c[2]}"/>`;
      else if (p.l) s += `<line class="sk-prop" x1="${p.l[0]}" y1="${p.l[1]}" x2="${p.l[2]}" y2="${p.l[3]}"/>`;
      else if (p === 'kb' || p === 'kb2') s += kbell(J.w1) + (p === 'kb2' ? kbell(J.w2) : '');
      else if (p === 'mb') s += `<circle class="sk-mb" cx="${((J.w1[0] + J.w2[0]) / 2).toFixed(1)}" cy="${((J.w1[1] + J.w2[1]) / 2 - 3).toFixed(1)}" r="7.5"/>`;
      else if (p === 'plate') s += `<circle class="sk-plate" cx="${J.w1[0].toFixed(1)}" cy="${J.w1[1].toFixed(1)}" r="10"/>`;
      else if (p === 'bbneck') s += `<circle class="sk-plate" cx="${(J.neck[0] - 3).toFixed(1)}" cy="${(J.neck[1] + 1).toFixed(1)}" r="10"/>`;
      else if (p === 'bbhip') s += `<circle class="sk-plate" cx="${J.hip[0].toFixed(1)}" cy="${(J.hip[1] - 9).toFixed(1)}" r="10"/>`;
      else if (p === 'wheel') s += `<circle class="sk-prop" cx="${J.w1[0].toFixed(1)}" cy="${(J.w1[1] + 3).toFixed(1)}" r="6"/>`;
      else if (p === 'cab2') s += `<line class="sk-prop" x1="12" y1="6" x2="12" y2="${L.G}"/><line class="sk-prop" x1="188" y1="6" x2="188" y2="${L.G}"/>` + ln([188, 30], J.w1, 'sk-band') + ln([12, 30], J.w2, 'sk-band');
      else if (p.kband) s += `<circle class="sk-prop-f" cx="${p.kband[0]}" cy="${p.kband[1]}" r="3"/>` + ln(p.kband, J.k1, 'sk-band');
      else if (p.trxb != null) s += ln([p.trxb, 0], J.t2, 'sk-strap') + `<circle class="sk-prop-f" cx="${p.trxb}" cy="2" r="3"/>`;
      else if (p === 'sl') s += [J.t1, J.t2, J.f1, J.f2].slice(0, 2).map((t, i) => { const f = i ? J.f2 : J.f1; return `<ellipse class="sk-slider" cx="${((t[0] + f[0]) / 2).toFixed(1)}" cy="${(Math.max(t[1], f[1]) + 1.5).toFixed(1)}" rx="6" ry="2"/>`; }).join('');
      else if (p === 'aw' || p === 'awh') s += (p === 'aw' ? [J.f1, J.f2, J.k1, J.k2] : [J.w1, J.w2, J.e1, J.e2]).slice(0, 2).map((a, i) => { const b = (p === 'aw' ? [J.k1, J.k2] : [J.e1, J.e2])[i], x = a[0] + (b[0] - a[0]) * 0.15, y = a[1] + (b[1] - a[1]) * 0.15; return `<circle class="sk-aw" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="3.6"/>`; }).join('');
      else if (p.land) { const e = [J.w1[0] + (J.w1[0] - p.land[0]) * 0.15, J.w1[1] + (J.w1[1] - p.land[1]) * 0.15]; s += ln(p.land, e, 'sk-prop'); }
    }
    const far = J.front ? 'sk-near' : 'sk-far';
    s += poly([J.sh2, J.e2, J.w2], far) + poly([J.hp2, J.k2, J.f2, J.t2], far);
    s += J.front ? poly([J.hp2, J.hp1], 'sk-near') + ln(J.hip, J.neck, 'sk-near') + poly([J.sh2, J.sh1], 'sk-near') : ln(J.hip, J.neck, 'sk-near');
    s += poly([J.hp1, J.k1, J.f1, J.t1], 'sk-near') + poly([J.sh1, J.e1, J.w1], 'sk-near');
    s += `<circle class="sk-head" cx="${J.head[0].toFixed(1)}" cy="${J.head[1].toFixed(1)}" r="${L.HD}"/>`;
    return s;
  }

  const live = new Set();
  let running = false;
  function loop(now) {
    for (const el of live) {
      if (!el.isConnected) { live.delete(el); continue; }
      const a = el.__anim, per = (a.per || 2.4) * 1000;
      const ph = ((now + (el.__off || 0)) % per) / per;
      el.innerHTML = inner(a, a.S ? ph : (1 - Math.cos(ph * 2 * Math.PI)) / 2);
    }
    if (live.size) requestAnimationFrame(loop); else running = false;
  }

  // Füllt alle <svg data-sk="id"> im Container. data-play="1" → animiert.
  function mount(root, exercises) {
    root.querySelectorAll('svg[data-sk]').forEach(el => {
      const ex = exercises[el.dataset.sk];
      if (!ex || !ex.anim) { el.innerHTML = ''; return; }
      el.__anim = ex.anim;
      if (el.dataset.play) { live.add(el); if (!running) { running = true; requestAnimationFrame(loop); } }
      else el.innerHTML = inner(ex.anim, ex.anim.S ? ex.anim.still / ex.anim.S.length : 0.85);
    });
  }

  window.Sketch = { inner, mount, solve };
})();
