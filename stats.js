/* ================= Stats: XP, Ränge, Körperteile, Fähigkeiten, Erfolge =================
   Alles wird aus dem Verlauf (data.log) berechnet – nichts verlässt das Gerät.
   Jede Übung hat in plan.json "mu" (Körperteile) und "at" (Fähigkeiten) mit Gewichten 1–3. */

const MUSCLES = [
  ['brust', 'Brust', 'Oberkörper'], ['schulter', 'Schultern', 'Oberkörper'], ['rotator', 'Rotatorenmanschette', 'Oberkörper'],
  ['obrueck', 'Oberer Rücken', 'Oberkörper'], ['lat', 'Latissimus', 'Oberkörper'],
  ['bizeps', 'Bizeps', 'Arme'], ['trizeps', 'Trizeps', 'Arme'], ['unterarm', 'Unterarme & Griff', 'Arme'],
  ['bauch', 'Bauch', 'Rumpf'], ['seite', 'Seitliche Bauchmuskeln', 'Rumpf'], ['unrueck', 'Unterer Rücken', 'Rumpf'],
  ['po', 'Gesäß', 'Beine'], ['huefte', 'Hüfte', 'Beine'], ['quad', 'Oberschenkel vorne', 'Beine'], ['beinbeuger', 'Oberschenkel hinten', 'Beine'],
  ['waden', 'Waden', 'Beine'], ['schienbein', 'Schienbein', 'Beine'], ['fuss', 'Füße', 'Beine'],
];
const ATTRS = [
  ['max', 'Maximalkraft', '🏋️'], ['explo', 'Explosivkraft', '⚡'], ['hyper', 'Muskelaufbau', '💪'], ['ausdauer', 'Kraftausdauer', '🔋'],
  ['kondi', 'Kondition', '🔥'], ['speed', 'Schnelligkeit', '💨'], ['stabil', 'Stabilität & Balance', '⚖️'], ['mobil', 'Mobilität', '🧘'], ['prehab', 'Gelenkschutz', '🛡️'],
];
const MU_NAME = Object.fromEntries(MUSCLES.map(m => [m[0], m[1]]));
const AT_NAME = Object.fromEntries(ATTRS.map(a => [a[0], a[1]]));
const CAT_ATTR = { Explosivkraft: 'explo', Maximalkraft: 'max', Looks: 'hyper', Kondition: 'kondi', BodyHealth: 'prehab' };
const SPORT_XP = {
  Volleyball: { sec: 1500, mu: { waden: 3, quad: 2, po: 2, schulter: 2, rotator: 1, bauch: 1, seite: 1, fuss: 1, unterarm: 1 }, at: { explo: 3, speed: 2, kondi: 2, stabil: 1 } },
  Tennis: { sec: 1500, mu: { waden: 2, quad: 2, seite: 2, schulter: 2, unterarm: 2, rotator: 1, fuss: 1 }, at: { speed: 3, kondi: 2, explo: 1, stabil: 1 } },
  Laufen: { sec: 1500, mu: { waden: 3, quad: 2, beinbeuger: 2, po: 1, fuss: 1 }, at: { kondi: 3, ausdauer: 2 } },
  Radfahren: { sec: 1500, mu: { quad: 3, po: 2, waden: 1 }, at: { kondi: 3, ausdauer: 2 } },
  Sonstiges: { sec: 900, mu: { quad: 1, bauch: 1, schulter: 1 }, at: { kondi: 2, ausdauer: 1 } },
};
const XP_PER_SEC = 0.25;          // 4 Sekunden echte Arbeit = 1 XP
const FULL_BONUS = 1.15;          // Workout komplett durchgezogen: +15 %
const RANKS = [
  ['Eisen', '#a3acb8', '#5d6570'], ['Bronze', '#e0995a', '#8a4b1c'], ['Silber', '#e6ebf2', '#8a94a3'], ['Gold', '#ffd75e', '#c48a0e'],
  ['Platin', '#6ff0da', '#178a7c'], ['Diamant', '#8fd3ff', '#2b6fd6'], ['Meister', '#d6a2ff', '#7b2fd0'], ['Legende', '#ff8a8a', '#d1173a'],
  ['Valhalla', '#ffe9a8', '#3a7bd5'], ['Nachfolger des Zeus', '#fff6c8', '#d4a017'],
];
const DIV = ['III', 'II', 'I'];
const MAX_LV = RANKS.length * 3; // 30
const TITLES = [[1, 'Rookie'], [4, 'Aufsteiger'], [8, 'Athlet'], [13, 'Kämpfer'], [19, 'Krieger'], [26, 'Gladiator'], [34, 'Elite'], [43, 'Champion'], [53, 'Titan'], [64, 'Koloss'], [76, 'Herkules'], [90, 'Olymp']];

/* ---------- Stufen ---------- */
const cumMu = L => Math.round(20 * L ** 2.1);   // Körperteile
const cumAt = L => Math.round(30 * L ** 2.1);   // Fähigkeiten
const cumPl = L => Math.round(1400 * L ** 1.25); // Gesamt-Level (ohne Obergrenze): ca. 1 Level pro Woche am Anfang, Olymp nach ~2 Jahren
function lvInfo(xp, cum, max = MAX_LV) {
  let L = 0;
  while (L < max && xp >= cum(L + 1)) L++;
  const a = L ? cum(L) : 0, b = L < max ? cum(L + 1) : a;
  return { lv: L, xp: Math.round(xp), from: a, to: b, need: Math.max(0, Math.ceil(b - xp)), frac: b > a ? Math.min(1, (xp - a) / (b - a)) : 1, maxed: L >= max };
}
const muLv = xp => lvInfo(xp, cumMu);
const atLv = xp => lvInfo(xp, cumAt);
const plLv = xp => lvInfo(xp, cumPl, 999);
const rankOf = lv => lv ? RANKS[Math.floor((lv - 1) / 3)] : null;
const rankName = lv => lv ? `${rankOf(lv)[0]} ${DIV[(lv - 1) % 3]}` : 'Ohne Rang';
const rankColor = lv => lv ? rankOf(lv)[1] : 'var(--line)';
const rankText = lv => lv ? `var(--rk${Math.floor((lv - 1) / 3)})` : 'var(--muted)';
const titleIdx = lv => { let t = 0; TITLES.forEach(([l], i) => { if (lv >= l) t = i; }); return t; };
const titleOf = lv => TITLES[titleIdx(lv)][1];
// Titel-Abzeichen: Bild aus ChatGPT (titles.webp, 12 Abzeichen in einer Reihe)
const titleImg = (i, size = 44, cls = '') => `<span class="timg ${cls}" style="--s:${size}px;background-position:${i * 100 / (TITLES.length - 1)}% 0"></span>`;
const nf = n => Math.round(n).toLocaleString('de-AT');

/* ---------- XP aus einem Eintrag ---------- */
const xpCache = new WeakMap();
const stepCache = {};
function workSecs(wid, kb) {
  const k = wid + (kb ? '|kb' : '');
  if (!stepCache[k]) { const s = {}; for (const st of buildSteps(wid, kb, true)) if (st.type === 'work' && st.ex) s[st.ex] = (s[st.ex] || 0) + st.time; stepCache[k] = s; }
  return stepCache[k];
}
function addW(target, weights, amount) {
  const sum = Object.values(weights).reduce((a, b) => a + b, 0) || 1;
  for (const k in weights) target[k] = (target[k] || 0) + amount * weights[k] / sum;
}
function logXp(l) {
  if (xpCache.has(l)) return xpCache.get(l);
  const r = { total: 0, mu: {}, at: {}, ex: {} };
  if (isOther(l)) {
    const s = SPORT_XP[l.act] || SPORT_XP.Sonstiges, xp = s.sec * XP_PER_SEC;
    r.total = xp; addW(r.mu, s.mu, xp); addW(r.at, s.at, xp);
  } else {
    const w = plan.workouts[l.wid];
    if (!w) { r.total = (l.min || 10) * 60 * XP_PER_SEC * 0.5; addW(r.at, { ausdauer: 1 }, r.total); }
    else {
      let secs = l.ex;
      if (!secs) { const all = workSecs(l.wid, hasKB(new Date(l.date + 'T12:00:00'))), f = l.partial ? 0.6 : 1; secs = {}; for (const k in all) secs[k] = all[k] * f; }
      const mult = l.partial ? 1 : FULL_BONUS, catA = CAT_ATTR[w.cat];
      for (const id in secs) {
        const ex = plan.exercises[id]; if (!ex) continue;
        const xp = secs[id] * XP_PER_SEC * mult;
        r.total += xp; r.ex[id] = (r.ex[id] || 0) + xp;
        addW(r.mu, ex.mu || { bauch: 1 }, xp);
        const at = { ...(ex.at || {}) }; if (catA) at[catA] = (at[catA] || 0) + 1.5;
        addW(r.at, at, xp);
      }
    }
  }
  xpCache.set(l, r);
  return r;
}

/* ---------- Gesamtauswertung ---------- */
function weekKey(d) { return dkey(monday(d)); }
function streaks(logs) {
  const wpw = (plan.goals || {}).workoutsPerWeek || 3, per = {};
  for (const l of logs) { const k = weekKey(new Date(l.date + 'T12:00:00')); per[k] = (per[k] || 0) + 1; }
  if (!logs.length) return { cur: 0, best: 0, thisWeek: 0, wpw };
  const first = monday(new Date([...logs].sort((a, b) => a.date.localeCompare(b.date))[0].date + 'T12:00:00'));
  let best = 0, run = 0;
  const thisW = weekKey(noon());
  for (let d = new Date(first); dkey(d) <= thisW; d = addDays(d, 7)) {
    const k = dkey(d), ok = (per[k] || 0) >= wpw;
    if (ok) { run++; best = Math.max(best, run); } else if (k !== thisW) run = 0;
  }
  return { cur: run, best, thisWeek: per[thisW] || 0, wpw };
}
let statsMemo = { key: null, val: null };
function computeStats(logs = data.log) {
  const key = logs === data.log ? `${logs.length}|${logs.length ? JSON.stringify(logs[logs.length - 1]) : ''}|${plan.version}` : null;
  if (key && statsMemo.key === key) return statsMemo.val;
  const s = { total: 0, mu: {}, at: {}, ex: {}, n: 0, full: 0, min: 0, sport: 0, minis: 0, large: 0, variety: 0, best: 0, last: {} };
  const wids = new Set();
  for (const l of logs) {
    const x = logXp(l);
    s.total += x.total; s.best = Math.max(s.best, x.total);
    for (const k in x.mu) { s.mu[k] = (s.mu[k] || 0) + x.mu[k]; if (x.mu[k] > 2 && (!s.last[k] || s.last[k] < l.date)) s.last[k] = l.date; }
    for (const k in x.at) s.at[k] = (s.at[k] || 0) + x.at[k];
    for (const k in x.ex) s.ex[k] = (s.ex[k] || 0) + x.ex[k];
    if (isOther(l)) { if (isSport(l)) s.sport++; continue; }
    s.n++; s.min += l.min || 0; if (!l.partial) s.full++;
    if (l.size === 'XS') s.minis++; if (l.size === 'L') s.large++;
    wids.add(l.wid);
  }
  s.variety = wids.size;
  s.mlv = Object.fromEntries(MUSCLES.map(([k]) => [k, muLv(s.mu[k] || 0)]));
  s.alv = Object.fromEntries(ATTRS.map(([k]) => [k, atLv(s.at[k] || 0)]));
  s.pl = plLv(s.total);
  s.streak = streaks(logs);
  s.maxMu = Math.max(0, ...Object.values(s.mlv).map(x => x.lv));
  s.ach = ACH.map(a => ({ id: a[0], name: a[1], desc: a[2], icon: a[3], cur: Math.min(a[5], a[4](s)), goal: a[5] })).map(a => ({ ...a, done: a.cur >= a.goal }));
  if (key) statsMemo = { key, val: s };
  return s;
}

/* ---------- Erfolge ---------- */
const mlvOf = (s, k) => (s.mlv[k] || { lv: 0 }).lv;
const ACH = [
  ['first', 'Der erste Schritt', 'Erstes Workout abgeschlossen', '🚀', s => s.n, 1],
  ['w10', 'Gewohnheit', '10 Workouts', '📅', s => s.n, 10],
  ['w25', 'Maschine', '25 Workouts', '⚙️', s => s.n, 25],
  ['w50', 'Unaufhaltsam', '50 Workouts', '🦾', s => s.n, 50],
  ['w100', 'Hundert', '100 Workouts', '💯', s => s.n, 100],
  ['h5', 'Fünf Stunden', '5 Stunden trainiert', '⏱️', s => Math.floor(s.min / 60), 5],
  ['h25', 'Ausdauer-Ass', '25 Stunden trainiert', '⌛', s => Math.floor(s.min / 60), 25],
  ['h100', 'Hundert Stunden', '100 Stunden trainiert', '🕰️', s => Math.floor(s.min / 60), 100],
  ['st2', 'Am Ball', '2 Wochen in Folge mind. 3 Einheiten', '🔥', s => s.streak.best, 2],
  ['st4', 'Monatsform', '4 Wochen in Folge', '☄️', s => s.streak.best, 4],
  ['st12', 'Quartal aus Stahl', '12 Wochen in Folge', '🌋', s => s.streak.best, 12],
  ['full10', 'Durchzieher', '10 Workouts komplett ohne Abbruch', '✅', s => s.full, 10],
  ['var10', 'Allrounder', '10 verschiedene Workouts', '🎲', s => s.variety, 10],
  ['minis', 'Mini-Meister', '10 Minis', '⚡', s => s.minis, 10],
  ['large', 'Großkaliber', 'Erstes Large-Workout', '🏔️', s => s.large, 1],
  ['sport25', 'Spielmacher', '25× Spielsport', '🏐', s => s.sport, 25],
  ['allbronze', 'Ganzkörper', 'Alle Körperteile mindestens Bronze', '🧍', s => MUSCLES.filter(([k]) => mlvOf(s, k) >= 4).length, MUSCLES.length],
  ['allsilver', 'Ganzkörper Silber', 'Alle Körperteile mindestens Silber', '🛡️', s => MUSCLES.filter(([k]) => mlvOf(s, k) >= 7).length, MUSCLES.length],
  ['gold1', 'Goldstück', 'Erster Gold-Rang', '🥇', s => s.maxMu >= 10 ? 1 : 0, 1],
  ['plat1', 'Platin', 'Erster Platin-Rang', '💠', s => s.maxMu >= 13 ? 1 : 0, 1],
  ['dia1', 'Diamantklasse', 'Erster Diamant-Rang', '💎', s => s.maxMu >= 16 ? 1 : 0, 1],
  ['leg1', 'Legende', 'Erster Legenden-Rang', '👑', s => s.maxMu >= 22 ? 1 : 0, 1],
  ['valh', 'Einzug nach Valhalla', 'Erster Valhalla-Rang', '🪓', s => s.maxMu >= 25 ? 1 : 0, 1],
  ['zeus', 'Blitz des Zeus', 'Erster Rang „Nachfolger des Zeus“', '⚡', s => s.maxMu >= 28 ? 1 : 0, 1],
  ['shin', 'Schienbeine aus Stahl', 'Schienbein auf Silber', '🦿', s => Math.min(7, mlvOf(s, 'schienbein')), 7],
  ['rot', 'Schulter-Schild', 'Rotatorenmanschette auf Gold', '🔰', s => Math.min(10, mlvOf(s, 'rotator')), 10],
  ['lvl10', 'Level 10', 'Gesamt-Level 10 erreicht', '⭐', s => Math.min(10, s.pl.lv), 10],
  ['lvl25', 'Level 25', 'Gesamt-Level 25 erreicht', '🌟', s => Math.min(25, s.pl.lv), 25],
  ['lvl50', 'Level 50', 'Gesamt-Level 50 erreicht', '🌠', s => Math.min(50, s.pl.lv), 50],
];

/* ---------- Grafik: Rang-Emblem ---------- */
// Rang-Embleme: Bild aus ChatGPT (ranks.webp, 10 Embleme in einer Reihe), Stufe III/II/I als Plakette darunter
function emblem(lv, size = 44, cls = '') {
  if (!lv) return `<svg class="emb ${cls}" width="${size}" height="${size}" viewBox="0 0 64 64"><path d="M32 4 56 13v19c0 14-10 23-24 28C18 55 8 46 8 32V13Z" fill="none" stroke="var(--muted)" stroke-width="2.5" stroke-dasharray="5 4" opacity=".6"/><text x="32" y="40" text-anchor="middle" font-size="20" font-weight="800" fill="var(--muted)">?</text></svg>`;
  const r = Math.floor((lv - 1) / 3), d = (lv - 1) % 3;
  return `<span class="emb rimg ${r >= 3 ? 'shine' : ''} ${r >= 8 ? 'valh' : ''} ${cls}" style="--s:${size}px;background-position:${r * 100 / (RANKS.length - 1)}% 0">${size >= 34 ? `<i class="dv" style="--c:${RANKS[r][2]}">${DIV[d]}</i>` : ''}</span>`;
}
const rankImg = (r, size = 44, cls = '') => `<span class="emb rimg ${r >= 8 ? 'valh' : ''} ${cls}" style="--s:${size}px;background-position:${r * 100 / (RANKS.length - 1)}% 0"></span>`;

/* ---------- Grafik: Körperkarte ---------- */
const BODY = {
  f: [
    ['schulter', 'e', 66, 86, 15, 12, -20], ['schulter', 'e', 134, 86, 15, 12, 20], ['brust', 'e', 86, 101, 15, 13, 0], ['brust', 'e', 114, 101, 15, 13, 0],
    ['bizeps', 'e', 56, 120, 8, 17, 10], ['bizeps', 'e', 144, 120, 8, 17, -10], ['unterarm', 'e', 48, 160, 7, 20, 12], ['unterarm', 'e', 152, 160, 7, 20, -12],
    ['bauch', 'r', 89, 116, 22, 52, 8], ['seite', 'e', 79, 142, 6, 21, -4], ['seite', 'e', 121, 142, 6, 21, 4], ['huefte', 'e', 88, 183, 9, 9, 20], ['huefte', 'e', 112, 183, 9, 9, -20],
    ['quad', 'e', 86, 228, 13, 35, 4], ['quad', 'e', 114, 228, 13, 35, -4], ['schienbein', 'e', 87, 304, 6, 27, 0], ['schienbein', 'e', 113, 304, 6, 27, 0],
    ['fuss', 'e', 85, 346, 10, 5, 0], ['fuss', 'e', 115, 346, 10, 5, 0],
  ],
  b: [
    ['schulter', 'e', 66, 86, 15, 12, -20], ['schulter', 'e', 134, 86, 15, 12, 20], ['obrueck', 'p', 'M100 70 124 84 114 108 100 116 86 108 76 84Z'],
    ['rotator', 'e', 81, 99, 7, 6, -20], ['rotator', 'e', 119, 99, 7, 6, 20], ['lat', 'e', 84, 128, 10, 22, 10], ['lat', 'e', 116, 128, 10, 22, -10],
    ['trizeps', 'e', 56, 120, 8, 17, 10], ['trizeps', 'e', 144, 120, 8, 17, -10], ['unterarm', 'e', 48, 160, 7, 20, 12], ['unterarm', 'e', 152, 160, 7, 20, -12],
    ['unrueck', 'r', 90, 144, 20, 30, 8], ['po', 'e', 88, 192, 13, 14, 0], ['po', 'e', 112, 192, 13, 14, 0],
    ['beinbeuger', 'e', 86, 240, 12, 30, 3], ['beinbeuger', 'e', 114, 240, 12, 30, -3], ['waden', 'e', 87, 294, 9, 22, 0], ['waden', 'e', 113, 294, 9, 22, 0],
    ['fuss', 'e', 86, 346, 9, 5, 0], ['fuss', 'e', 114, 346, 9, 5, 0],
  ],
};
function bodyBase(ox) {
  const c = 'var(--card2)';
  return `<g fill="${c}" transform="translate(${ox} 0)"><circle cx="100" cy="40" r="17"/><rect x="92" y="54" width="16" height="16" rx="5"/>
    <rect x="70" y="70" width="60" height="122" rx="24"/><ellipse cx="57" cy="118" rx="11" ry="24" transform="rotate(10 57 118)"/><ellipse cx="143" cy="118" rx="11" ry="24" transform="rotate(-10 143 118)"/>
    <ellipse cx="48" cy="160" rx="9" ry="23" transform="rotate(12 48 160)"/><ellipse cx="152" cy="160" rx="9" ry="23" transform="rotate(-12 152 160)"/><circle cx="43" cy="187" r="8"/><circle cx="157" cy="187" r="8"/>
    <ellipse cx="86" cy="235" rx="16" ry="48"/><ellipse cx="114" cy="235" rx="16" ry="48"/><ellipse cx="87" cy="303" rx="10" ry="32"/><ellipse cx="113" cy="303" rx="10" ry="32"/></g>`;
}
function bodyMap(s, recent = {}) {
  const shape = (x, ox) => {
    const [k, t] = x, lv = s.mlv[k].lv, fill = lv ? rankColor(lv) : '#3a3f48', op = lv ? 0.55 + 0.45 * Math.min(1, lv / 12) : 0.55;
    const a = `data-act="mu" data-k="${k}" class="mu ${recent[k] ? 'hot' : ''} ${lv >= 10 ? 'glow' : ''}" fill="${fill}" fill-opacity="${op}" stroke="rgba(0,0,0,.35)" stroke-width="1"`;
    if (t === 'e') return `<ellipse ${a} cx="${x[2] + ox}" cy="${x[3]}" rx="${x[4]}" ry="${x[5]}" transform="rotate(${x[6]} ${x[2] + ox} ${x[3]})"/>`;
    if (t === 'r') return `<rect ${a} x="${x[2] + ox}" y="${x[3]}" width="${x[4]}" height="${x[5]}" rx="${x[6]}"/>`;
    return `<path ${a} d="${x[2]}" transform="translate(${ox} 0)"/>`;
  };
  return `<svg class="body" viewBox="0 0 400 372"><defs><filter id="mglow"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
    ${bodyBase(0)}${bodyBase(200)}${BODY.f.map(x => shape(x, 0)).join('')}${BODY.b.map(x => shape(x, 200)).join('')}
    <text x="100" y="368" text-anchor="middle" class="bl">Vorne</text><text x="300" y="368" text-anchor="middle" class="bl">Hinten</text></svg>`;
}

/* ---------- Grafik: Netz der Fähigkeiten ---------- */
function radar(s) {
  const n = ATTRS.length, cx = 150, cy = 140, R = 100;
  const pt = (i, f) => { const a = -Math.PI / 2 + i * 2 * Math.PI / n; return [cx + Math.cos(a) * R * f, cy + Math.sin(a) * R * f]; };
  const ring = f => ATTRS.map((_, i) => pt(i, f).join(',')).join(' ');
  const top = Math.min(MAX_LV, Math.max(6, Math.ceil((Math.max(...ATTRS.map(([k]) => s.alv[k].lv)) + 1) / 3) * 3));
  const vals = ATTRS.map(([k]) => Math.max(0.06, Math.min(1, (s.alv[k].lv + s.alv[k].frac) / top)));
  return `<svg class="radar" viewBox="0 0 300 290"><defs><linearGradient id="rg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffd75e"/><stop offset="1" stop-color="#ff5d8f"/></linearGradient></defs>
    ${[0.25, 0.5, 0.75, 1].map(f => `<polygon points="${ring(f)}" fill="none" stroke="var(--line)" stroke-width="1"/>`).join('')}
    ${ATTRS.map((_, i) => { const [x, y] = pt(i, 1); return `<line x1="${cx}" y1="${cy}" x2="${x}" y2="${y}" stroke="var(--line)"/>`; }).join('')}
    <polygon class="rpoly" points="${vals.map((v, i) => pt(i, v).join(',')).join(' ')}" fill="url(#rg)" fill-opacity=".45" stroke="url(#rg)" stroke-width="2.5" stroke-linejoin="round"/>
    ${ATTRS.map(([k, , e], i) => { const [x, y] = pt(i, 1.17); return `<text x="${x}" y="${y + 6}" text-anchor="middle" font-size="18" data-act="at" data-k="${k}">${e}</text>`; }).join('')}</svg>`;
}

/* ---------- Bausteine ---------- */
function lvBar(info, color, cls = '') {
  return `<div class="xbar ${cls}"><i style="width:${Math.round(info.frac * 100)}%;background:${color}"></i></div>`;
}
function muRow(k, s) {
  const i = s.mlv[k];
  return `<button class="srow" data-act="mu" data-k="${k}">${emblem(i.lv, 40)}<div class="grow"><div class="srow-t"><b>${esc(MU_NAME[k])}</b><span class="rk" style="color:${rankText(i.lv)}">${rankName(i.lv)}</span></div>
    ${lvBar(i, rankColor(i.lv) === 'var(--line)' ? 'var(--muted)' : rankColor(i.lv))}<div class="tiny muted">${i.maxed ? 'Höchster Rang erreicht' : `${nf(i.xp)} XP · noch ${nf(i.need)} bis ${rankName(i.lv + 1)}`}</div></div></button>`;
}
function atRow(k, s) {
  const i = s.alv[k], a = ATTRS.find(x => x[0] === k);
  return `<button class="srow" data-act="at" data-k="${k}">${emblem(i.lv, 40)}<div class="grow"><div class="srow-t"><b>${a[2]} ${esc(a[1])}</b><span class="rk" style="color:${rankText(i.lv)}">${rankName(i.lv)}</span></div>
    ${lvBar(i, rankColor(i.lv) === 'var(--line)' ? 'var(--muted)' : rankColor(i.lv))}<div class="tiny muted">${i.maxed ? 'Höchster Rang erreicht' : `${nf(i.xp)} XP · noch ${nf(i.need)} bis ${rankName(i.lv + 1)}`}</div></div></button>`;
}
// Welches Workout bringt einem Körperteil/einer Fähigkeit am meisten XP?
function bestWorkouts(kind, k, n = 3) {
  const kb = hasKB(), sizes = { XS: 'XS', S: 'S', M: 'M', L: 'L' }, out = [];
  for (const [sz, s] of Object.entries(plan.sizes)) {
    const list = [...(s.workouts || []), ...(sz === 'M' ? s.home || [] : []), ...(sz === 'S' && kb ? s.kb || [] : [])];
    for (const wid of list) {
      const w = plan.workouts[wid]; if (!w) continue;
      const secs = workSecs(wid, kb); let xp = 0;
      for (const id in secs) {
        const ex = plan.exercises[id]; if (!ex) continue;
        let wts = kind === 'mu' ? ex.mu : { ...(ex.at || {}) };
        if (kind === 'at' && CAT_ATTR[w.cat]) wts[CAT_ATTR[w.cat]] = (wts[CAT_ATTR[w.cat]] || 0) + 1.5;
        const sum = Object.values(wts || {}).reduce((a, b) => a + b, 0) || 1;
        xp += secs[id] * XP_PER_SEC * FULL_BONUS * ((wts || {})[k] || 0) / sum;
      }
      if (xp > 1) out.push({ wid, sz: sizes[sz], xp, w });
    }
  }
  return out.sort((a, b) => b.xp - a.xp).slice(0, n);
}
function nearRanks(s, n = 3) {
  const all = [...MUSCLES.map(([k]) => ({ kind: 'mu', k, i: s.mlv[k], name: MU_NAME[k] })), ...ATTRS.map(([k]) => ({ kind: 'at', k, i: s.alv[k], name: AT_NAME[k] }))];
  return all.filter(x => !x.i.maxed && x.i.lv > 0).sort((a, b) => a.i.need - b.i.need).slice(0, n);
}

/* ---------- Stats-Seite (ersetzt „Fortschritt“) ---------- */
function vProgress() {
  const s = computeStats(), pl = s.pl, st = s.streak;
  const recent = {}; const lim = dkey(addDays(noon(), -2)); for (const k in s.last) if (s.last[k] >= lim) recent[k] = 1;
  const near = nearRanks(s);
  const groups = [...new Set(MUSCLES.map(m => m[2]))];
  const achDone = s.ach.filter(a => a.done).length;
  const hrs = s.min >= 60 ? `${Math.floor(s.min / 60)}:${pad(s.min % 60)}` : `0:${pad(s.min)}`;
  $app.innerHTML = `<div class="top"><h1>Stats</h1><span class="lvchip">LV ${pl.lv}</span></div>
    <div class="hero">
      <div class="hero-l" data-act="levels"><div class="lvring" style="--f:${pl.frac}"><b>${pl.lv}</b><span>LEVEL</span></div></div>
      <div class="grow"><div class="hero-tt">${titleImg(titleIdx(pl.lv), 42)}<div class="hero-t">${esc(titleOf(pl.lv))}</div></div><div class="muted small">${nf(s.total)} XP gesamt</div>
        ${lvBar(pl, 'linear-gradient(90deg,#ffd75e,#ff5d8f)', 'big')}<div class="tiny muted">noch ${nf(pl.need)} XP bis Level ${pl.lv + 1}</div></div>
    </div>
    <div class="ovbtns"><button class="ovb" data-act="levels">📈 Level & Titel</button><button class="ovb" data-act="ranks">🏅 Rang-Übersicht</button></div>
    <div class="kpis"><div><b>🔥 ${st.cur}</b><span>Serie</span></div><div><b>${s.n}</b><span>Workouts</span></div><div><b>${hrs}</b><span>Stunden</span></div><div><b>${achDone}/${ACH.length}</b><span>Erfolge</span></div></div>
    <div class="streakbar">${Array.from({ length: st.wpw }, (_, i) => `<i class="${i < st.thisWeek ? 'on' : ''}"></i>`).join('')}<span class="tiny muted">${st.thisWeek >= st.wpw ? 'Wochenziel geschafft – Serie läuft weiter!' : `Diese Woche ${st.thisWeek}/${st.wpw} Einheiten für die Serie`}</span></div>
    ${near.length ? `<div class="section"><h3>Gleich aufsteigen</h3><div class="card near">${near.map(x => {
      const bw = bestWorkouts(x.kind, x.k, 1)[0], per = bw ? bw.xp : 0, nW = per ? Math.max(1, Math.ceil(x.i.need / per)) : null;
      return `<div class="nr"><button class="grow nr-b" data-act="${x.kind}" data-k="${x.k}">${emblem(x.i.lv + 1, 34, 'ghost')}<div class="grow"><b>${esc(x.name)}</b><div class="tiny muted">noch ${nf(x.i.need)} XP bis <span style="color:${rankText(x.i.lv + 1)}">${rankName(x.i.lv + 1)}</span>${nW ? ` · ≈ ${nW} Workout${nW > 1 ? 's' : ''}` : ''}</div>${lvBar(x.i, rankColor(x.i.lv))}</div></button>
        ${bw ? `<button class="gobtn" data-act="go-wo" data-wid="${bw.wid}" data-sz="${bw.sz}">Los</button>` : ''}</div>`;
    }).join('')}</div></div>` : ''}
    <div class="section"><h3>Körperkarte</h3><div class="card bodycard">${bodyMap(s, recent)}
      <button class="rlegend" data-act="ranks">${RANKS.map((r, i) => `<span><i style="background:${r[1]}"></i>${r[0]}</span>`).join('')}</button><p class="tiny muted" style="margin:6px 0 0;text-align:center">Tippe auf einen Muskel. Pulsierend = in den letzten 2 Tagen trainiert.</p></div></div>
    <div class="section"><h3>Körperteile</h3>${groups.map(g => `<div class="card srows"><div class="sgh">${esc(g)}</div>${MUSCLES.filter(m => m[2] === g).map(([k]) => muRow(k, s)).join('')}</div>`).join('')}</div>
    <div class="section"><h3>Kraft & Funktionalität</h3><div class="card">${radar(s)}</div><div class="card srows" style="margin-top:10px">${ATTRS.map(([k]) => atRow(k, s)).join('')}</div></div>
    <div class="section"><h3>Erfolge · ${achDone}/${ACH.length}</h3><div class="achgrid">${s.ach.map(a => `<button class="ach ${a.done ? 'on' : ''}" data-act="ach" data-k="${a.id}"><span class="ai">${a.icon}</span><b>${esc(a.name)}</b>${a.done ? '' : `<span class="ap"><i style="width:${Math.round(a.cur / a.goal * 100)}%"></i></span>`}</button>`).join('')}</div></div>
    <div class="section"><h3>Rekorde</h3><div class="card rows">
      <div class="r"><div class="e">🏆</div><div class="grow">Meiste XP in einem Training</div><b>${nf(s.best)}</b></div>
      <div class="r"><div class="e">🔥</div><div class="grow">Längste Wochen-Serie</div><b>${st.best}</b></div>
      <div class="r"><div class="e">✅</div><div class="grow">Komplett durchgezogen</div><b>${s.full}</b></div>
      <div class="r"><div class="e">🏐</div><div class="grow">Spielsport-Einheiten</div><b>${s.sport}</b></div></div>
      <p class="tiny muted" style="margin-top:10px">XP: 4 Sekunden echte Arbeit = 1 XP, komplett durchgezogen +15 %. Spielsport zählt mit. Alles bleibt auf deinem Gerät.</p></div>`;
  if (!data.seen) setTimeout(() => revealAll(s), 350);
  else { const ups = diffSeen(s); if (ups.ranks.length || ups.ach.length || ups.lv) setTimeout(() => celebrateSheet(ups, s), 300); }
}

/* ---------- Gesehene Stände (für Rang-Aufstiege) ---------- */
function seenSnap(s) { return { pl: s.pl.lv, m: Object.fromEntries(MUSCLES.map(([k]) => [k, s.mlv[k].lv])), a: Object.fromEntries(ATTRS.map(([k]) => [k, s.alv[k].lv])), ach: s.ach.filter(a => a.done).map(a => a.id) }; }
function diffSeen(s, seen = data.seen) {
  const z = seen || { pl: 0, m: {}, a: {}, ach: [] }, ranks = [];
  for (const [k] of MUSCLES) { const o = z.m[k] || 0, n = s.mlv[k].lv; if (n > o) ranks.push({ kind: 'mu', k, name: MU_NAME[k], from: o, to: n }); }
  for (const [k] of ATTRS) { const o = z.a[k] || 0, n = s.alv[k].lv; if (n > o) ranks.push({ kind: 'at', k, name: AT_NAME[k], from: o, to: n }); }
  ranks.sort((a, b) => b.to - a.to);
  return { ranks, ach: s.ach.filter(a => a.done && !(z.ach || []).includes(a.id)), lv: s.pl.lv > (z.pl || 0) ? { from: z.pl || 0, to: s.pl.lv } : null };
}
function markSeen(s) { data.seen = seenSnap(s); save(); }
function revealAll(s) {
  const ups = diffSeen(s, null);
  if (!ups.ranks.length) { markSeen(s); return; }
  celebrateSheet(ups, s, `Deine Ränge sind da!`, `Aus ${s.n} Workout${s.n === 1 ? '' : 's'}${s.sport ? ` und ${s.sport}× Spielsport` : ''} berechnet.`);
}
function celebrateSheet(ups, s, title, sub) {
  const big = ups.ranks.slice(0, 12);
  sheet(`<div class="cele"><div class="cele-h">${title || (ups.ranks.length ? 'Rang-Aufstieg!' : ups.lv ? 'Level-Up!' : 'Neuer Erfolg!')}</div>
    ${sub ? `<p class="muted" style="margin:4px 0 14px">${esc(sub)}</p>` : ''}
    ${ups.lv ? `<div class="lvup pop">${titleImg(titleIdx(ups.lv.to), 64)}<span>Level</span><b>${ups.lv.from} → ${ups.lv.to}</b><span>${esc(titleOf(ups.lv.to))}</span></div>` : ''}
    <div class="upgrid">${big.map((u, i) => `<div class="up pop" style="animation-delay:${0.15 + i * 0.09}s">${emblem(u.to, 58)}<b>${esc(u.name)}</b><span style="color:${rankText(u.to)}">${rankName(u.to)}</span></div>`).join('')}</div>
    ${ups.ranks.length > big.length ? `<p class="tiny muted">+ ${ups.ranks.length - big.length} weitere</p>` : ''}
    ${ups.ach.map((a, i) => `<div class="achpop pop" style="animation-delay:${0.3 + (big.length + i) * 0.09}s"><span class="ai">${a.icon}</span><div><b>${esc(a.name)}</b><div class="tiny muted">${esc(a.desc)}</div></div></div>`).join('')}
    <button class="btn primary" data-act="close-layer" style="margin-top:16px">Weiter</button></div>`);
  confetti(ups.ranks.length + (ups.lv ? 6 : 0) + ups.ach.length * 3);
  fanfare(ups.ranks.length > 0 || !!ups.lv);
  markSeen(s);
}

/* ---------- Übersichten: Level/Titel und Ränge ---------- */
function levelsSheet() {
  const s = computeStats(), lv = s.pl.lv, wk = Math.max(1, avgWeekXp(s));
  const rows = TITLES.map(([l, n], i) => {
    const next = TITLES[i + 1], done = lv >= l, here = done && (!next || lv < next[0]);
    const need = Math.max(0, cumPl(l) - s.total), weeks = Math.ceil(need / wk);
    return `<div class="tl ${done ? 'done' : ''} ${here ? 'here' : ''}">${titleImg(i, here ? 56 : 46, done ? '' : 'dim')}<div class="grow"><b>${esc(n)}</b><div class="tiny muted">ab Level ${l} · ${nf(cumPl(l))} XP</div>
      ${here && next ? `${lvBar({ frac: Math.min(1, (s.total - cumPl(l)) / (cumPl(next[0]) - cumPl(l))) }, 'linear-gradient(90deg,#ffd75e,#ff5d8f)')}<div class="tiny muted">Du bist hier · Level ${lv} · noch ${nf(cumPl(next[0]) - s.total)} XP bis ${esc(next[1])}</div>` : ''}
      ${!done ? `<div class="tiny muted">noch ${nf(need)} XP · ≈ ${weeks < 9 ? weeks + ' Woche' + (weeks > 1 ? 'n' : '') : Math.round(weeks / 4.3) + ' Monate'}</div>` : ''}</div>${here ? '<span class="youchip">DU</span>' : ''}</div>`;
  }).join('');
  sheet(`<h2>Level & Titel</h2><p class="muted small">Alle XP zählen fürs Gesamt-Level. Zeiten geschätzt aus deinem Schnitt von ${nf(wk)} XP pro Woche.</p><div class="tline">${rows}</div><button class="link" data-act="close-layer">Schließen</button>`);
}
function avgWeekXp(s) {
  const dates = data.log.map(l => l.date).sort(); if (!dates.length) return 1000;
  const days = Math.max(14, (noon() - new Date(dates[0] + 'T12:00:00')) / 864e5 + 1);
  return s.total / days * 7;
}
function ranksSheet() {
  const s = computeStats();
  const cnt = RANKS.map(() => ({ mu: [], at: [] })); const none = { mu: [], at: [] };
  for (const [k, n] of MUSCLES) { const lv = s.mlv[k].lv; (lv ? cnt[Math.floor((lv - 1) / 3)] : none).mu.push(n); }
  for (const [k, n] of ATTRS) { const lv = s.alv[k].lv; (lv ? cnt[Math.floor((lv - 1) / 3)] : none).at.push(n); }
  const rows = RANKS.map((r, i) => {
    const c = cnt[i], tot = c.mu.length + c.at.length;
    return `<div class="rkrow ${tot ? 'has' : ''}">${rankImg(i, 58, tot ? '' : 'dim')}<div class="grow"><div class="srow-t"><b style="color:var(--rk${i})">${r[0]}</b>${tot ? `<span class="youchip">${tot}× DU</span>` : ''}</div>
      <div class="tiny muted">Körperteil: ${DIV.map((d, j) => `${d} ab ${nf(cumMu(i * 3 + j + 1))}`).join(' · ')} XP</div>
      <div class="tiny muted">Fähigkeit: ${DIV.map((d, j) => `${d} ab ${nf(cumAt(i * 3 + j + 1))}`).join(' · ')} XP</div>
      ${tot ? `<div class="rkwho">${[...c.mu, ...c.at].map(n => `<span>${esc(n)}</span>`).join('')}</div>` : ''}</div></div>`;
  }).reverse().join('');
  sheet(`<h2>Rang-Übersicht</h2><p class="muted small">Jeder Körperteil und jede Fähigkeit hat einen eigenen Rang, je mit Stufe III → II → I. Bei „DU“ siehst du, was gerade in diesem Rang ist.</p>
    ${rows}${none.mu.length + none.at.length ? `<div class="rkrow">${emblem(0, 58)}<div class="grow"><b>Ohne Rang</b><div class="rkwho">${[...none.mu, ...none.at].map(n => `<span>${esc(n)}</span>`).join('')}</div></div></div>` : ''}
    <button class="link" data-act="close-layer">Schließen</button>`);
}

/* ---------- Detail-Sheets ---------- */
function ladder(lv) {
  return `<div class="ladder">${RANKS.map((r, i) => { const l = i * 3 + 3, on = lv >= i * 3 + 1; return `<button class="lad ${on ? 'on' : ''} ${lv && Math.floor((lv - 1) / 3) === i ? 'here' : ''}" data-act="ranks">${rankImg(i, 30, on ? '' : 'off')}<span>${r[0]}</span></button>`; }).join('')}</div>`;
}
function detailSheet(kind, k) {
  const s = computeStats(), i = kind === 'mu' ? s.mlv[k] : s.alv[k], name = kind === 'mu' ? MU_NAME[k] : AT_NAME[k];
  const exs = Object.entries(s.ex).map(([id, xp]) => { const ex = plan.exercises[id]; if (!ex) return null; const w = (kind === 'mu' ? ex.mu : ex.at) || {}; const sum = Object.values(w).reduce((a, b) => a + b, 0) || 1; return [id, xp * (w[k] || 0) / sum]; })
    .filter(x => x && x[1] > 0.5).sort((a, b) => b[1] - a[1]).slice(0, 5);
  const bw = bestWorkouts(kind, k, 3);
  const last = kind === 'mu' && s.last[k] ? new Date(s.last[k] + 'T12:00:00') : null;
  sheet(`<div class="det">${emblem(i.lv, 96, 'pop')}<h2 style="margin-top:8px">${esc(name)}</h2>
    <div class="rk big" style="color:${rankText(i.lv)}">${rankName(i.lv)}</div>
    ${lvBar(i, i.lv ? rankColor(i.lv) : 'var(--muted)', 'big')}
    <div class="muted small">${i.maxed ? `${nf(i.xp)} XP – höchster Rang!` : `${nf(i.xp)} XP · noch <b style="color:var(--text)">${nf(i.need)} XP</b> bis ${rankName(i.lv + 1)}`}</div>
    ${last ? `<div class="tiny muted" style="margin-top:4px">Zuletzt trainiert: ${WDS[last.getDay()]}, ${last.getDate()}.${last.getMonth() + 1}.</div>` : ''}</div>
    ${ladder(i.lv)}
    ${bw.length ? `<h3 style="margin-top:18px">Bringt am meisten XP</h3><div class="card rows">${bw.map(b => `<div class="r"><div class="e" style="background:${color(b.sz)}">${b.sz}</div><div class="grow"><div>${esc(b.w.title)}</div><div class="tiny muted">≈ +${nf(b.xp)} XP für ${esc(name)}</div></div><button class="gobtn" data-act="go-wo" data-wid="${b.wid}" data-sz="${b.sz}">Los</button></div>`).join('')}</div>` : ''}
    ${exs.length ? `<h3 style="margin-top:18px">Deine Top-Übungen</h3><div class="card rows">${exs.map(([id, xp]) => `<div class="r"><div class="grow">${esc(plan.exercises[id].name)}</div><span class="num muted">${nf(xp)} XP</span></div>`).join('')}</div>` : ''}
    <button class="link" data-act="close-layer">Schließen</button>`);
}
function achSheet(id) {
  const a = computeStats().ach.find(x => x.id === id); if (!a) return;
  sheet(`<div class="det"><div class="ai huge ${a.done ? 'pop' : 'locked'}">${a.icon}</div><h2>${esc(a.name)}</h2><p class="muted">${esc(a.desc)}</p>
    ${a.done ? '<div class="rk big" style="color:#ffd75e">Freigeschaltet ✓</div>' : `<div class="xbar big"><i style="width:${Math.round(a.cur / a.goal * 100)}%;background:linear-gradient(90deg,#ffd75e,#ff5d8f)"></i></div><div class="muted small">${nf(a.cur)} / ${nf(a.goal)}</div>`}</div>
    <button class="link" data-act="close-layer">Schließen</button>`);
}

/* ---------- Belohnung nach dem Workout ---------- */
function vDoneStats() {
  const r = ui.result, w = plan.workouts[r.wid];
  document.documentElement.style.setProperty('--accent', color(r.size));
  if (!r.spoken) { r.spoken = true; say(DONE_LINES[r.partial ? 0 : 1]); }
  const after = computeStats(), before = computeStats(data.log.slice(0, -1)), gained = after.total - before.total;
  const ups = diffSeen(after, data.seen || seenSnap(before));
  const gains = MUSCLES.map(([k]) => ({ k, xp: (after.mu[k] || 0) - (before.mu[k] || 0), b: before.mlv[k], a: after.mlv[k] })).filter(x => x.xp >= 1).sort((x, y) => y.xp - x.xp);
  const agains = ATTRS.map(([k, n, e]) => ({ k, n, e, xp: (after.at[k] || 0) - (before.at[k] || 0) })).filter(x => x.xp >= 1).sort((x, y) => y.xp - x.xp).slice(0, 4);
  const pb = before.pl, pa = after.pl, lvUp = pa.lv > pb.lv;
  const bar = (b, a, col) => `<div class="xbar"><i class="grow-in" style="width:${Math.round((a.lv > b.lv ? 0 : b.frac) * 100)}%;background:${col}" data-to="${Math.round(a.frac * 100)}"></i></div>`;
  $app.innerHTML = `<div class="donewrap">
    <div class="xphead"><div class="check pop">✓</div><h1>${r.partial ? 'Gut gemacht.' : 'Geschafft!'}</h1>
      <p class="muted" style="margin:6px 0 0">${esc(plan.sizes[r.size].label)} · ${esc(w ? w.title : '')}${r.partial ? ' · teilweise zählt auch' : ''}</p>
      <div class="xpbig"><span>+</span><b id="xpcount" data-to="${Math.round(gained)}">0</b><span>XP</span></div>
      ${!r.partial ? '<div class="tiny muted">inkl. +15 % Bonus fürs Durchziehen</div>' : ''}</div>
    <div class="card lvcard ${lvUp ? 'lvflash' : ''}"><div class="srow-t">${titleImg(titleIdx(pa.lv), 34, lvUp ? 'pop' : '')}<b class="grow" style="margin-left:8px">Level ${pa.lv}${lvUp ? ` <span class="lvupchip">LEVEL UP!</span>` : ''}</b><span class="muted small">${esc(titleOf(pa.lv))}</span></div>
      ${bar(pb, pa, 'linear-gradient(90deg,#ffd75e,#ff5d8f)')}<div class="tiny muted">noch ${nf(pa.need)} XP bis Level ${pa.lv + 1}</div></div>
    ${ups.ranks.length ? `<div class="section"><h3>Rang-Aufstiege</h3><div class="upgrid">${ups.ranks.map((u, i) => `<button class="up pop" style="animation-delay:${0.9 + i * 0.12}s" data-act="${u.kind}" data-k="${u.k}">${emblem(u.to, 60)}<b>${esc(u.name)}</b><span style="color:${rankText(u.to)}">${rankName(u.to)}</span></button>`).join('')}</div></div>` : ''}
    ${ups.ach.length ? `<div class="section"><h3>Neue Erfolge</h3>${ups.ach.map((a, i) => `<div class="achpop pop" style="animation-delay:${1.1 + i * 0.12}s"><span class="ai">${a.icon}</span><div><b>${esc(a.name)}</b><div class="tiny muted">${esc(a.desc)}</div></div></div>`).join('')}</div>` : ''}
    ${gains.length ? `<div class="section"><h3>Trainiert</h3><div class="card srows">${gains.map(g => `<button class="srow" data-act="mu" data-k="${g.k}">${emblem(g.a.lv, 36)}<div class="grow"><div class="srow-t"><b>${esc(MU_NAME[g.k])}</b><span class="xpplus">+${nf(g.xp)} XP</span></div>
      ${bar(g.b, g.a, rankColor(g.a.lv))}<div class="tiny muted"><span style="color:${rankText(g.a.lv)}">${rankName(g.a.lv)}</span>${g.a.maxed ? '' : ` · noch ${nf(g.a.need)} bis ${rankName(g.a.lv + 1)}`}</div></div></button>`).join('')}</div></div>` : ''}
    ${agains.length ? `<div class="section"><h3>Fähigkeiten</h3><div class="chips2">${agains.map(a => `<span class="chip3">${a.e} ${esc(a.n)} <b>+${nf(a.xp)}</b></span>`).join('')}</div></div>` : ''}
    <div class="section"><div class="card streakcard">🔥 <b>${after.streak.cur} ${after.streak.cur === 1 ? 'Woche' : 'Wochen'}</b> Serie · diese Woche ${after.streak.thisWeek}/${after.streak.wpw}</div></div>
    <button class="btn primary" data-go="home" style="margin-top:20px">Weiter</button><button class="link" data-tab="progress">Alle Stats ansehen</button></div>`;
  if (!r.animated) {
    r.animated = true;
    countUp(document.getElementById('xpcount'), 1100);
    setTimeout(() => document.querySelectorAll('.grow-in').forEach(el => { el.style.width = el.dataset.to + '%'; }), 450);
    setTimeout(() => { if (ups.ranks.length || lvUp || ups.ach.length) { confetti(12 + ups.ranks.length * 4); fanfare(true); } else fanfare(false); }, 900);
    markSeen(after);
  } else { document.getElementById('xpcount').textContent = nf(gained); document.querySelectorAll('.grow-in').forEach(el => { el.style.transition = 'none'; el.style.width = el.dataset.to + '%'; }); }
}
function countUp(el, ms) {
  if (!el) return; const to = +el.dataset.to, t0 = performance.now();
  const f = t => { const p = Math.min(1, (t - t0) / ms), e = 1 - (1 - p) ** 3; el.textContent = nf(to * e); if (p < 1) requestAnimationFrame(f); else el.classList.add('pop'); };
  requestAnimationFrame(f);
}
function fanfare(big) {
  try {
    const notes = big ? [523, 659, 784, 1047, 1319] : [659, 880];
    notes.forEach((f, i) => setTimeout(() => beep(f, i === notes.length - 1 ? 0.3 : 0.11), i * 110));
    if (navigator.vibrate) navigator.vibrate(big ? [30, 40, 30, 40, 80] : 30);
  } catch (e) {}
}
function confetti(n = 20) {
  const c = document.createElement('canvas'); c.className = 'confetti'; document.body.appendChild(c);
  const dpr = window.devicePixelRatio || 1; c.width = innerWidth * dpr; c.height = innerHeight * dpr;
  const x = c.getContext('2d'); x.scale(dpr, dpr);
  const cols = ['#ffd75e', '#ff5d8f', '#6ff0da', '#8fd3ff', '#d6a2ff', '#34d399', '#fb923c'];
  const P = Array.from({ length: Math.min(220, 40 + n * 8) }, () => ({ x: innerWidth / 2 + (Math.random() - .5) * 80, y: innerHeight * 0.35, vx: (Math.random() - .5) * 13, vy: -Math.random() * 13 - 4, s: 5 + Math.random() * 6, r: Math.random() * 6, vr: (Math.random() - .5) * .4, c: cols[Math.random() * cols.length | 0] }));
  const t0 = performance.now();
  const f = t => {
    const el = t - t0; x.clearRect(0, 0, innerWidth, innerHeight);
    for (const p of P) { p.vy += 0.38; p.vx *= 0.99; p.x += p.vx; p.y += p.vy; p.r += p.vr; x.save(); x.translate(p.x, p.y); x.rotate(p.r); x.globalAlpha = Math.max(0, 1 - el / 2600); x.fillStyle = p.c; x.fillRect(-p.s / 2, -p.s / 4, p.s, p.s / 2); x.restore(); }
    if (el < 2600) requestAnimationFrame(f); else c.remove();
  };
  requestAnimationFrame(f);
}

/* ---------- Eingaben ---------- */
document.addEventListener('click', ev => {
  const el = ev.target.closest('[data-act="mu"],[data-act="at"],[data-act="ach"],[data-act="go-wo"],[data-act="levels"],[data-act="ranks"]');
  if (!el) return;
  ev.stopPropagation();
  const a = el.dataset.act;
  if (a === 'mu' || a === 'at') detailSheet(a, el.dataset.k);
  else if (a === 'ach') achSheet(el.dataset.k);
  else if (a === 'levels') levelsSheet();
  else if (a === 'ranks') ranksSheet();
  else if (a === 'go-wo') { closeLayer(); ui.edit = false; ui.size = el.dataset.sz; ui.wid = el.dataset.wid; ui.view = 'preview'; render(); window.scrollTo(0, 0); }
}, true);
