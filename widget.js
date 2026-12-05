// Fitness-Widget für Scriptable (wird vom Loader automatisch von GitHub geladen)
// Ruhe: "Starte jetzt dein Workout:" + Play-Knopf.
// Läuft: links Gesamt-Timer, rechts Übungs-Timer (blau) bzw. Pause (grün) + aktuelle Übung.

const CONFIG = {
  appUrl: "https://fischeld.github.io/fitness/",
  reminders: [{ h: 17, m: 30 }], // tägliche Erinnerung, z. B. [{ h: 7, m: 30 }, { h: 18, m: 0 }]
  stepNotifications: true,       // Mitteilung mit Ton bei jedem Wechsel (auch bei gesperrtem Bildschirm)
  voice: true,                   // Sprachansage, solange die Timer-Ansicht in Scriptable offen ist
};

const fm = FileManager.local();
const dir = fm.documentsDirectory();
const planPath = fm.joinPath(dir, "fitness-plan-cache.json");
const statePath = fm.joinPath(dir, "fitness-widget-session.json");
const NOTE = "fitness-step-";

// ---------- Plan ----------
async function loadPlan() {
  try {
    const req = new Request(CONFIG.appUrl + "plan.json?t=" + Date.now());
    req.timeoutInterval = 10;
    const plan = await req.loadJSON();
    if (!plan || !plan.sizes) throw new Error("Ungültiger Plan");
    fm.writeString(planPath, JSON.stringify(plan));
    return plan;
  } catch (e) {
    if (fm.fileExists(planPath)) {
      const p = JSON.parse(fm.readString(planPath));
      if (p && p.sizes) return p;
    }
    return null;
  }
}

// ---------- Gleiche Logik wie in der App ----------
const pad = n => String(n).padStart(2, "0");
const dkey = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
const dayNum = d => Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5);
const hasKB = (plan, d) => !!(plan.equipment && plan.equipment.kb) && dkey(d) >= plan.equipment.kb.from;
function smallFor(plan, d) {
  const list = plan.sizes.S.workouts;
  return list[dayNum(d) % list.length];
}
const TIMING = plan => Object.assign({ perRep: 3, setup: 5, min: 20, switch: 5, prep: 10 }, plan.timing || {});
function workDur(plan, x) {
  const t = TIMING(plan);
  if (x.dur) return x.dur;
  if (x.time) return x.time;
  const n = x.reps * (x.side ? 2 : 1);
  return Math.max(t.min, Math.ceil((n * t.perRep + t.setup) / 5) * 5);
}
function amountText(st) {
  if (st.reps && !st.timed) return `${st.reps} Wdh.${st.perSide ? " pro Seite" : ""}`;
  return st.time >= 60 ? `${Math.round(st.time / 60)} Min` : `${st.time} s`;
}
function buildSteps(plan, wid, kb) {
  const w = plan.workouts[wid], t = TIMING(plan), out = [], groups = [];
  out.push({ type: "rest", time: t.prep, prep: true });
  for (const b of w.blocks) {
    const R = b.rounds || 1;
    for (let r = 1; r <= R; r++) for (const x0 of b.items) {
      const x = kb && x0.kb ? x0.kb : x0;
      const ex = plan.exercises[x.ex] || { name: x.ex, cue: "" };
      const g = groups.length;
      groups.push({ name: ex.name, sets: x.sets, x, first: out.length, kb: x !== x0 });
      for (let s = 1; s <= x.sets; s++) {
        const base = { type: "work", g, name: ex.name, cue: ex.cue, set: s, sets: x.sets, reps: x.reps, round: r, rounds: R };
        if (x.time && x.side) {
          out.push({ ...base, side: "Links", time: x.time, timed: true });
          out.push({ type: "rest", time: t.switch, switchSide: true, g });
          out.push({ ...base, side: "Rechts", time: x.time, timed: true });
        } else out.push({ ...base, time: workDur(plan, x), timed: !!x.time, perSide: !!x.side });
        if (x.rest) out.push({ type: "rest", time: x.rest, g });
      }
      groups[g].last = out.length - 1;
    }
  }
  while (out.length && out[out.length - 1].type === "rest") out.pop();
  let at = 0;
  for (const st of out) { st.at = at; at += st.time; }
  out.groups = groups;
  out.total = at;
  return out;
}
const nextWork = (steps, i) => { for (let j = i + 1; j < steps.length; j++) if (steps[j].type === "work") return steps[j]; return null; };
function setLine(st) {
  return [st.side, st.rounds > 1 ? `Runde ${st.round}/${st.rounds}` : "", st.sets > 1 ? `Satz ${st.set}/${st.sets}` : ""].filter(Boolean).join(" · ");
}
function clock(s) { s = Math.max(0, Math.floor(s)); return `${Math.floor(s / 60)}:${pad(s % 60)}`; }

// ---------- Laufendes Workout ----------
function readState() {
  try { return fm.fileExists(statePath) ? JSON.parse(fm.readString(statePath)) : null; } catch (e) { return null; }
}
function writeState(s) { if (s) fm.writeString(statePath, JSON.stringify(s)); else if (fm.fileExists(statePath)) fm.remove(statePath); }

// Wo stehen wir gerade? null = kein Workout aktiv
function position(plan, state, now = Date.now()) {
  if (!state || !plan || !plan.workouts[state.wid]) return null;
  const steps = buildSteps(plan, state.wid, state.kb);
  const el = (now - state.start) / 1000;
  if (el >= steps.total) return { done: true, steps };
  let i = 0;
  while (i + 1 < steps.length && steps[i + 1].at <= el) i++;
  const st = steps[i];
  return { steps, i, st, elapsed: el, left: st.at + st.time - el, end: new Date(state.start + (st.at + st.time) * 1000), next: nextWork(steps, i) };
}

async function clearStepNotes() {
  try {
    const pending = await Notification.allPending();
    const ids = pending.map(n => n.identifier).filter(id => id && id.startsWith(NOTE));
    if (ids.length) await Notification.removePending(ids);
  } catch (e) {}
}
async function scheduleStepNotes(plan, state) {
  await clearStepNotes();
  if (!CONFIG.stepNotifications) return;
  const steps = buildSteps(plan, state.wid, state.kb);
  let n = 0;
  for (let i = 1; i < steps.length && n < 46; i++, n++) {
    const st = steps[i], nx = nextWork(steps, i), note = new Notification();
    note.identifier = NOTE + i;
    if (st.type === "rest") {
      note.title = st.switchSide ? "↔︎ Seite wechseln" : `🟢 Pause · ${st.time} s`;
      note.body = nx ? `Als Nächstes: ${nx.name}` : "";
    } else {
      note.title = `🔵 ${st.name}`;
      note.body = [amountText(st), setLine(st)].filter(Boolean).join(" · ");
    }
    note.sound = "default";
    note.setTriggerDate(new Date(state.start + st.at * 1000));
    await note.schedule();
  }
  const fin = new Notification();
  fin.identifier = NOTE + "fertig";
  fin.title = "✅ Workout geschafft!";
  fin.body = "Stark. Trag es in der App unter „+ Anderes Training“ → Widget-Workout ein.";
  fin.sound = "default";
  fin.setTriggerDate(new Date(state.start + steps.total * 1000));
  await fin.schedule();
}

async function startWorkout(plan) {
  const now = new Date();
  const state = { start: Date.now(), wid: smallFor(plan, now), kb: hasKB(plan, now), day: dkey(now) };
  writeState(state);
  try { await scheduleStepNotes(plan, state); } catch (e) { console.log("Mitteilungen: " + e); }
  return state;
}
async function stopWorkout() { writeState(null); await clearStepNotes(); }

// ---------- Tägliche Erinnerung ----------
async function scheduleReminders(plan) {
  const PREFIX = "fitness-reminder-";
  const pending = await Notification.allPending();
  const old = pending.map(n => n.identifier).filter(id => id && id.startsWith(PREFIX));
  if (old.length) await Notification.removePending(old);
  const now = new Date();
  for (let i = 0; i < 7; i++) {
    const day = new Date(now); day.setDate(now.getDate() + i);
    const w = plan.workouts[smallFor(plan, day)];
    for (const r of CONFIG.reminders) {
      const t = new Date(day); t.setHours(r.h, r.m, 0, 0);
      if (t <= now) continue;
      const n = new Notification();
      n.identifier = PREFIX + t.toISOString();
      n.title = "Starte jetzt dein Workout 💪";
      n.body = `${w.title} · ${plan.sizes.S.duration}`;
      n.sound = "default";
      n.setTriggerDate(t);
      await n.schedule();
    }
  }
}

// ---------- Widget ----------
const C = {
  bgTop: Color.dynamic(new Color("#ffffff"), new Color("#1a1d22")),
  bgBottom: Color.dynamic(new Color("#eef0f4"), new Color("#0e1013")),
  text: Color.dynamic(new Color("#111317"), new Color("#f1f3f6")),
  muted: Color.dynamic(new Color("#6b7280"), new Color("#8a919d")),
  work: Color.dynamic(new Color("#3b82f6"), new Color("#60a5fa")),
  rest: Color.dynamic(new Color("#10b981"), new Color("#34d399")),
  workBg: Color.dynamic(new Color("#3b82f6", 0.14), new Color("#60a5fa", 0.18)),
  restBg: Color.dynamic(new Color("#10b981", 0.14), new Color("#34d399", 0.18)),
};
function txt(stack, s, font, color, lines = 1) {
  const t = stack.addText(s);
  t.font = font; t.textColor = color; t.lineLimit = lines; t.minimumScaleFactor = 0.6;
  return t;
}
function timer(stack, date, font, color) {
  const d = stack.addDate(date);
  d.applyTimerStyle(); d.font = font; d.textColor = color; d.lineLimit = 1; d.minimumScaleFactor = 0.6;
  return d;
}
function playButton(stack, size) {
  const b = stack.addStack();
  b.size = new Size(size, size); b.cornerRadius = size / 2; b.backgroundColor = C.work; b.centerAlignContent();
  const img = b.addImage(SFSymbol.named("play.fill").image);
  img.imageSize = new Size(size * 0.42, size * 0.42); img.tintColor = Color.white();
  return b;
}
function background(w) {
  const g = new LinearGradient(); g.colors = [C.bgTop, C.bgBottom]; g.locations = [0, 1];
  w.backgroundGradient = g;
}

function idleWidget(family) {
  const w = new ListWidget();
  w.url = URLScheme.forRunningScript() + "?start=1";
  const tomorrow = new Date(); tomorrow.setDate(tomorrow.getDate() + 1); tomorrow.setHours(0, 5, 0, 0);
  w.refreshAfterDate = tomorrow;
  if (family === "accessoryInline") { w.addText("▶ Starte jetzt dein Workout"); return w; }
  if (family === "accessoryCircular") {
    w.addAccessoryWidgetBackground = true;
    const img = w.addImage(SFSymbol.named("play.fill").image); img.imageSize = new Size(22, 22); img.centerAlignImage();
    return w;
  }
  if (family === "accessoryRectangular") {
    txt(w, "Starte jetzt", Font.semiboldSystemFont(13), Color.white());
    txt(w, "dein Workout: ▶", Font.boldSystemFont(16), Color.white());
    return w;
  }
  background(w);
  w.setPadding(16, 16, 16, 16);
  if (family === "small") {
    txt(w, "Starte jetzt dein Workout:", Font.boldSystemFont(18), C.text, 3);
    w.addSpacer();
    const row = w.addStack(); row.addSpacer(); playButton(row, 52);
    return w;
  }
  const row = w.addStack(); row.centerAlignContent();
  txt(row, "Starte jetzt dein Workout:", Font.boldSystemFont(22), C.text, 2);
  row.addSpacer(12);
  playButton(row, family === "large" ? 84 : 68);
  return w;
}

function runningWidget(pos, state, family) {
  const w = new ListWidget();
  w.url = URLScheme.forRunningScript();
  w.refreshAfterDate = pos.end;
  const isRest = pos.st.type === "rest", show = isRest ? pos.next : pos.st;
  const col = isRest ? C.rest : C.work, colBg = isRest ? C.restBg : C.workBg;
  const label = isRest ? (pos.st.prep ? "GLEICH GEHT'S LOS" : pos.st.switchSide ? "SEITE WECHSELN" : "PAUSE") : "ÜBUNG";
  const start = new Date(state.start);
  const name = show ? show.name : "";
  const detail = show ? (isRest ? "als Nächstes" : [amountText(show), setLine(show)].filter(Boolean).join(" · ")) : "";

  if (family === "accessoryInline") { w.addText(`${isRest ? "🟢" : "🔵"} ${name}`); return w; }
  if (family === "accessoryCircular") {
    w.addAccessoryWidgetBackground = true;
    const t = timer(w, pos.end, Font.boldSystemFont(14), Color.white()); t.centerAlignText();
    return w;
  }
  if (family === "accessoryRectangular") {
    const r = w.addStack();
    timer(r, start, Font.semiboldSystemFont(12), Color.white()); r.addSpacer(6);
    timer(r, pos.end, Font.boldSystemFont(12), Color.white());
    txt(w, name, Font.boldSystemFont(15), Color.white(), 2);
    return w;
  }

  background(w);
  if (family === "small") {
    w.setPadding(12, 12, 12, 12);
    const top = w.addStack(); top.centerAlignContent();
    txt(top, "GESAMT ", Font.semiboldSystemFont(10), C.muted);
    timer(top, start, Font.semiboldMonospacedSystemFont(13), C.text);
    w.addSpacer(6);
    const box = w.addStack(); box.layoutVertically(); box.backgroundColor = colBg; box.cornerRadius = 14; box.setPadding(8, 10, 8, 10);
    const bw = box.addStack(); bw.addSpacer(); // volle Breite
    txt(box, label, Font.boldSystemFont(10), col);
    timer(box, pos.end, Font.heavyMonospacedSystemFont(30), col);
    w.addSpacer(6);
    txt(w, name, Font.boldSystemFont(14), C.text, 2);
    return w;
  }

  // Mittel / groß: links Gesamt, rechts Übung/Pause + aktuelle Übung
  w.setPadding(14, 14, 14, 14);
  const row = w.addStack(); row.spacing = 12;
  const left = row.addStack(); left.layoutVertically(); left.size = new Size(family === "large" ? 120 : 112, 0);
  left.addSpacer();
  txt(left, "GESAMT", Font.semiboldSystemFont(11), C.muted);
  timer(left, start, Font.heavyMonospacedSystemFont(34), C.text);
  txt(left, `von ${clock(pos.steps.total)}`, Font.systemFont(11), C.muted);
  left.addSpacer();
  const right = row.addStack(); right.layoutVertically(); right.backgroundColor = colBg; right.cornerRadius = 16; right.setPadding(10, 12, 10, 12);
  const rTop = right.addStack(); rTop.centerAlignContent();
  txt(rTop, label, Font.boldSystemFont(11), col); rTop.addSpacer();
  right.addSpacer(2);
  timer(right, pos.end, Font.heavyMonospacedSystemFont(30), col);
  right.addSpacer(4);
  txt(right, name, Font.boldSystemFont(15), C.text, 2);
  txt(right, detail, Font.systemFont(11), C.muted, 1);
  right.addSpacer();
  if (family === "large") {
    w.addSpacer(10);
    const steps = pos.steps, curG = show ? show.g : -1;
    for (const g of steps.groups.slice(Math.max(0, curG), Math.max(0, curG) + 6)) {
      const done = g.last < pos.i;
      txt(w, `${g.first <= pos.i && !done ? "▶︎ " : done ? "✓ " : "   "}${g.name}`, Font.systemFont(13), g === steps.groups[curG] ? col : C.muted);
    }
  }
  return w;
}

// ---------- Timer-Ansicht in Scriptable ----------
async function liveView(plan) {
  const table = new UITable();
  table.showSeparators = true;
  let lastIdx = -1, stopped = false, finished = false;
  const say = t => { if (CONFIG.voice) try { Speech.speak(t); } catch (e) {} };

  const build = () => {
    table.removeAllRows();
    const state = readState(), pos = position(plan, state);
    if (!pos || pos.done) {
      if (pos && pos.done && !finished) { finished = true; say("Geschafft! Stark."); writeState(null); }
      const h = new UITableRow(); h.isHeader = true; h.height = 90;
      const c = h.addText(finished ? "Geschafft ✓" : "Kein Workout aktiv", finished ? "Trag es in der App ein: + Anderes Training → Widget-Workout" : "Tippe unten auf Start.");
      c.titleFont = Font.boldSystemFont(30); c.subtitleColor = Color.gray(); table.addRow(h);
      const r = new UITableRow(); r.height = 64; r.dismissOnSelect = false;
      const s = r.addText(`▶  ${plan.workouts[smallFor(plan, new Date())].title} starten`); s.titleColor = C.work; s.titleFont = Font.boldSystemFont(18);
      r.onSelect = async () => { finished = false; stopped = false; lastIdx = -1; await startWorkout(plan); build(); };
      table.addRow(r);
      table.reload();
      return;
    }
    const isRest = pos.st.type === "rest", show = isRest ? pos.next : pos.st, col = isRest ? C.rest : C.work;
    if (pos.i !== lastIdx) {
      lastIdx = pos.i;
      if (isRest) say(pos.st.prep ? `Gleich geht's los. Als Erstes: ${show ? show.name : ""}.` : pos.st.switchSide ? "Seite wechseln." : `Pause. Als Nächstes: ${show ? show.name : ""}.`);
      else say(`${pos.st.name}. ${pos.st.timed ? pos.st.time + " Sekunden" : pos.st.reps + " Wiederholungen"}.`);
    }
    // Timer-Zeile: links gesamt, rechts Übung/Pause
    const t = new UITableRow(); t.height = 118;
    const a = t.addText(clock(pos.elapsed), `Gesamt · von ${clock(pos.steps.total)}`); a.widthWeight = 50;
    a.titleFont = Font.heavyMonospacedSystemFont(46); a.subtitleColor = Color.gray();
    const b = t.addText(clock(pos.left), isRest ? (pos.st.prep ? "Gleich geht's los" : pos.st.switchSide ? "Seite wechseln" : "Pause") : "Übung");
    b.widthWeight = 50; b.rightAligned(); b.titleFont = Font.heavyMonospacedSystemFont(46); b.titleColor = col; b.subtitleColor = col;
    table.addRow(t);
    // Aktuelle Übung
    if (show) {
      const c = new UITableRow(); c.height = 92; c.backgroundColor = isRest ? C.restBg : C.workBg;
      const x = c.addText(show.name, `${isRest ? "Als Nächstes · " : ""}${[amountText(show), setLine(show)].filter(Boolean).join(" · ")}\n${show.cue || ""}`);
      x.titleFont = Font.boldSystemFont(24); x.subtitleFont = Font.systemFont(14); x.subtitleColor = Color.gray();
      table.addRow(c);
    }
    const stop = new UITableRow(); stop.height = 50; stop.dismissOnSelect = false;
    const sc = stop.addText("■  Workout beenden"); sc.titleColor = Color.red(); sc.titleFont = Font.semiboldSystemFont(16);
    stop.onSelect = async () => {
      const al = new Alert(); al.title = "Workout beenden?"; al.addDestructiveAction("Beenden"); al.addCancelAction("Weitermachen");
      if ((await al.present()) === 0) { await stopWorkout(); stopped = true; build(); }
    };
    table.addRow(stop);
    // Alle Übungen
    const h = new UITableRow(); h.isHeader = true; h.height = 36;
    const hc = h.addText("ALLE ÜBUNGEN"); hc.titleFont = Font.semiboldSystemFont(13); hc.titleColor = Color.gray();
    table.addRow(h);
    const curG = show ? show.g : -1;
    pos.steps.groups.forEach((g, gi) => {
      const done = g.last < pos.i, now = gi === curG;
      const r = new UITableRow(); r.height = 46;
      const x = g.x;
      const amt = `${x.sets > 1 ? x.sets + " × " : ""}${x.reps ? x.reps + " Wdh." : x.time >= 60 ? Math.round(x.time / 60) + " Min" : x.time + " s"}${x.side ? " pro Seite" : ""}`;
      const n = r.addText(`${done ? "✓  " : now ? "▶︎  " : ""}${g.name}${g.kb ? "  (KB)" : ""}`); n.widthWeight = 68;
      n.titleColor = now ? col : done ? Color.gray() : C.text; n.titleFont = now ? Font.boldSystemFont(16) : Font.systemFont(16);
      const m = r.addText(amt); m.widthWeight = 32; m.rightAligned(); m.titleColor = Color.gray(); m.titleFont = Font.systemFont(14);
      table.addRow(r);
    });
    table.reload();
  };

  build();
  const tm = Timer.schedule(1000, true, () => { if (!stopped) build(); });
  await table.present(true);
  tm.invalidate();
}

// ---------- Start ----------
const plan = await loadPlan();
const q = (args && args.queryParameters) || {};
if (plan) { try { await scheduleReminders(plan); } catch (e) { console.log("Erinnerungen: " + e); } }

if (config.runsInWidget || config.runsInAccessoryWidget) {
  let w;
  if (!plan) { w = new ListWidget(); w.addText("Plan nicht erreichbar."); }
  else {
    const state = readState(), pos = position(plan, state);
    if (pos && pos.done) writeState(null);
    w = pos && !pos.done ? runningWidget(pos, state, config.widgetFamily) : idleWidget(config.widgetFamily);
  }
  Script.setWidget(w);
} else if (!plan) {
  const a = new Alert(); a.title = "Fitness"; a.message = "Plan nicht erreichbar – Internet prüfen."; a.addAction("OK"); await a.present();
} else {
  const state = readState(), pos = position(plan, state);
  if (q.start && (!pos || pos.done)) await startWorkout(plan);
  if (q.stop) await stopWorkout();
  await liveView(plan);
}
Script.complete();
