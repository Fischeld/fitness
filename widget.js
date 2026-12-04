// Fitness-Widget für Scriptable (wird vom Loader automatisch von GitHub geladen)
// Zeigt das heutige Small-Workout und plant eine tägliche Erinnerung.

const CONFIG = {
  appUrl: "https://fischeld.github.io/fitness/",
  reminders: [{ h: 17, m: 30 }], // Erinnerungszeiten, z. B. [{ h: 7, m: 30 }, { h: 18, m: 0 }]
};

const WD = ["Sonntag", "Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag"];
const fm = FileManager.local();
const cachePath = fm.joinPath(fm.documentsDirectory(), "fitness-plan-cache.json");

async function loadPlan() {
  try {
    const req = new Request(CONFIG.appUrl + "plan.json?t=" + Date.now());
    req.timeoutInterval = 10;
    const plan = await req.loadJSON();
    if (!plan || !plan.sizes) throw new Error("Ungültiger Plan");
    fm.writeString(cachePath, JSON.stringify(plan));
    return plan;
  } catch (e) {
    if (fm.fileExists(cachePath)) {
      const p = JSON.parse(fm.readString(cachePath));
      if (p && p.sizes) return p;
    }
    return null;
  }
}

// Gleiche Logik wie in der App: Small wechselt täglich
function dayNum(d) {
  return Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5);
}
function smallFor(plan, d) {
  const list = plan.sizes.S.workouts;
  return plan.workouts[list[dayNum(d) % list.length]];
}

async function scheduleReminders(plan) {
  const PREFIX = "fitness-reminder-";
  const pending = await Notification.allPending();
  const old = pending.map(n => n.identifier).filter(id => id && id.startsWith(PREFIX));
  if (old.length) await Notification.removePending(old);
  const now = new Date();
  for (let i = 0; i < 7; i++) {
    const day = new Date(now);
    day.setDate(now.getDate() + i);
    const w = smallFor(plan, day);
    for (const r of CONFIG.reminders) {
      const t = new Date(day);
      t.setHours(r.h, r.m, 0, 0);
      if (t <= now) continue;
      const n = new Notification();
      n.identifier = PREFIX + t.toISOString();
      n.title = "Zeit für ein kleines Workout 💪";
      n.body = `Small: ${w.title} · ${plan.sizes.S.duration}`;
      n.sound = "default";
      n.setTriggerDate(t);
      await n.schedule();
    }
  }
}

const C = {
  bgTop: Color.dynamic(new Color("#ffffff"), new Color("#1a1d22")),
  bgBottom: Color.dynamic(new Color("#eef0f4"), new Color("#0e1013")),
  text: Color.dynamic(new Color("#111317"), new Color("#f1f3f6")),
  muted: Color.dynamic(new Color("#6b7280"), new Color("#8a919d")),
  S: Color.dynamic(new Color("#10b981"), new Color("#34d399")),
  M: Color.dynamic(new Color("#3b82f6"), new Color("#60a5fa")),
  L: Color.dynamic(new Color("#8b5cf6"), new Color("#a78bfa")),
  XS: Color.dynamic(new Color("#d97706"), new Color("#fbbf24")),
};

function txt(stack, s, font, color, lines = 1) {
  const t = stack.addText(s);
  t.font = font; t.textColor = color; t.lineLimit = lines; t.minimumScaleFactor = 0.7;
  return t;
}

function badge(stack, letter, color, size) {
  const b = stack.addStack();
  b.size = new Size(size, size);
  b.cornerRadius = size * 0.3;
  b.backgroundColor = color;
  b.centerAlignContent();
  const t = b.addText(letter);
  t.font = Font.heavySystemFont(size * 0.45);
  t.textColor = new Color("#06281b");
  return b;
}

function buildWidget(plan, family) {
  const w = new ListWidget();
  w.url = URLScheme.forRunningScript(); // Tippen öffnet die Heute-Ansicht
  const now = new Date();
  const tomorrow = new Date(now); tomorrow.setDate(now.getDate() + 1); tomorrow.setHours(0, 5, 0, 0);
  w.refreshAfterDate = tomorrow;
  if (!plan) { w.addText("Plan nicht erreichbar."); return w; }

  const s = plan.sizes.S, today = smallFor(plan, now);

  if (family === "accessoryInline") { w.addText(`💪 Small: ${today.title}`); return w; }
  if (family === "accessoryCircular") {
    w.addAccessoryWidgetBackground = true;
    const t = w.addText("S"); t.font = Font.heavySystemFont(22); t.centerAlignText();
    const u = w.addText(s.duration); u.font = Font.systemFont(9); u.centerAlignText();
    return w;
  }
  if (family === "accessoryRectangular") {
    txt(w, "HEUTE · SMALL", Font.semiboldSystemFont(11), Color.white());
    txt(w, today.title, Font.boldSystemFont(15), Color.white(), 2);
    txt(w, `${s.duration} · ${s.where}`, Font.systemFont(12), Color.white());
    return w;
  }

  const g = new LinearGradient();
  g.colors = [C.bgTop, C.bgBottom]; g.locations = [0, 1];
  w.backgroundGradient = g;
  w.setPadding(16, 16, 16, 16);

  if (family === "small") {
    badge(w, "S", C.S, 34);
    w.addSpacer(10);
    txt(w, today.title, Font.boldSystemFont(17), C.text, 2);
    w.addSpacer(2);
    txt(w, `${s.duration} · ${s.where}`, Font.systemFont(12), C.muted);
    w.addSpacer();
    return w;
  }

  // Mittel und groß
  const head = w.addStack();
  head.centerAlignContent();
  badge(head, "S", C.S, 44);
  head.addSpacer(12);
  const col = head.addStack(); col.layoutVertically();
  txt(col, `${WD[now.getDay()].toUpperCase()} · HEUTE`, Font.semiboldSystemFont(11), C.S);
  txt(col, today.title, Font.boldSystemFont(19), C.text);
  txt(col, `${s.duration} · ${s.where}`, Font.systemFont(13), C.muted);
  w.addSpacer();
  const alt = w.addStack();
  alt.centerAlignContent();
  txt(alt, "oder", Font.systemFont(12), C.muted);
  alt.addSpacer(8);
  for (const k of ["M", "L"]) {
    badge(alt, k, C[k], 20);
    alt.addSpacer(5);
    txt(alt, `${plan.sizes[k].label} ${plan.sizes[k].duration}`, Font.mediumSystemFont(12), C.muted);
    alt.addSpacer(12);
  }
  return w;
}

// ---------- App (Heute-Ansicht) ----------
async function runApp(plan) {
  const table = new UITable();
  table.showSeparators = true;
  const now = new Date();
  const header = (title, subtitle) => {
    const r = new UITableRow(); r.isHeader = true; r.height = subtitle ? 70 : 44;
    const c = r.addText(title, subtitle);
    c.titleFont = Font.boldSystemFont(subtitle ? 30 : 15);
    if (subtitle) { c.subtitleFont = Font.systemFont(15); c.subtitleColor = Color.gray(); } else c.titleColor = Color.gray();
    table.addRow(r);
  };
  const line = (title, right, color) => {
    const r = new UITableRow(); r.height = 48;
    const c = r.addText(title); c.widthWeight = 75; c.titleFont = Font.systemFont(17); if (color) c.titleColor = color;
    const d = r.addText(right || ""); d.widthWeight = 25; d.rightAligned(); d.titleColor = Color.gray();
    table.addRow(r);
  };
  if (!plan) {
    header("Fitness", "Plan nicht erreichbar – Internet prüfen.");
  } else {
    const s = plan.sizes.S, w = smallFor(plan, now);
    header(w.title, `${WD[now.getDay()]} · Small · ${s.duration} · ${s.where}`);
    for (const b of w.blocks) {
      header(b.name.toUpperCase());
      for (const x of b.items) {
        const ex = plan.exercises[x.ex] || { name: x.ex };
        const amount = x.time ? (x.time >= 60 ? `${Math.round(x.time / 60)} Min` : `${x.time} s`) : `${x.reps}`;
        line(ex.name, `${x.sets > 1 ? x.sets + " × " : ""}${amount}${x.side ? " /Seite" : ""}`);
      }
    }
    header("ODER");
    for (const k of ["XS", "M", "L"]) if (plan.sizes[k]) line(plan.sizes[k].label, `${plan.sizes[k].duration} · ${plan.sizes[k].where}`, C[k] || null);
    header("ERINNERUNG");
    line(CONFIG.reminders.map(r => `${r.h}:${String(r.m).padStart(2, "0")}`).join(", ") + " Uhr", "täglich");
    const hint = new UITableRow(); hint.height = 70;
    const hc = hint.addText("Zum Trainieren die Fitness-App auf dem Home-Bildschirm öffnen.");
    hc.titleColor = Color.gray(); hc.titleFont = Font.systemFont(14);
    table.addRow(hint);
  }
  await table.present(false);
}

const plan = await loadPlan();
if (plan) { try { await scheduleReminders(plan); } catch (e) { console.log("Erinnerungen: " + e); } }

if (config.runsInWidget || config.runsInAccessoryWidget) {
  Script.setWidget(buildWidget(plan, config.widgetFamily));
} else {
  await runApp(plan);
}
Script.complete();
