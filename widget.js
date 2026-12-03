// Fitness-Widget für die iPhone-App „Scriptable“
// Zeigt das heutige Training aus plan.json und plant tägliche Erinnerungen.
// Unterstützt: Home-Bildschirm (klein, mittel, groß) und Sperrbildschirm.

// ===================== EINSTELLUNGEN =====================
const CONFIG = {
  // Adresse deiner Web-App auf GitHub Pages (mit / am Ende)
  appUrl: "https://fischeld.github.io/fitness/",
  // Erinnerungszeiten (24-h-Format). Mehrere möglich, z. B. [{ h: 7, m: 30 }, { h: 18, m: 0 }]
  reminders: [{ h: 17, m: 30 }],
  // Auch an Ruhetagen erinnern?
  remindOnRestDays: false,
};
// ==========================================================

const WD = ["Sonntag", "Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag"];
const fm = FileManager.local();
const cachePath = fm.joinPath(fm.documentsDirectory(), "fitness-plan-cache.json");

async function loadPlan() {
  try {
    const req = new Request(CONFIG.appUrl + "plan.json?t=" + Date.now());
    req.timeoutInterval = 10;
    const plan = await req.loadJSON();
    if (!plan || !plan.week) throw new Error("Ungültiger Plan");
    fm.writeString(cachePath, JSON.stringify(plan));
    return plan;
  } catch (e) {
    if (fm.fileExists(cachePath)) return JSON.parse(fm.readString(cachePath));
    return null;
  }
}

function workoutFor(plan, date) {
  return plan.week[String(date.getDay())] || { title: "Kein Plan", rest: true };
}

function dayOfYear(d) {
  return Math.floor((d - new Date(d.getFullYear(), 0, 0)) / 864e5);
}

function summary(w) {
  if (w.rest) return w.focus || "Regeneration";
  const ex = w.exercises || [];
  const sets = ex.reduce((a, x) => a + x.sets, 0);
  return `${ex.length} Übungen · ${sets} Sätze`;
}

// ---------- Erinnerungen ----------
async function scheduleReminders(plan) {
  const PREFIX = "fitness-reminder-";
  const pending = await Notification.allPending();
  const old = pending.map(n => n.identifier).filter(id => id && id.startsWith(PREFIX));
  if (old.length) await Notification.removePending(old);

  const now = new Date();
  for (let i = 0; i < 7; i++) {
    const day = new Date(now);
    day.setDate(now.getDate() + i);
    const w = workoutFor(plan, day);
    if (w.rest && !CONFIG.remindOnRestDays) continue;
    for (const r of CONFIG.reminders) {
      const t = new Date(day);
      t.setHours(r.h, r.m, 0, 0);
      if (t <= now) continue;
      const n = new Notification();
      n.identifier = `${PREFIX}${t.toISOString()}`;
      n.title = w.rest ? "Ruhetag 😌" : `Zeit fürs Training: ${w.title} 💪`;
      n.body = w.rest ? (w.focus || "Regeneration") : summary(w);
      n.sound = "default";
      n.setTriggerDate(t);
      await n.schedule();
    }
  }
}

// ---------- Widget-Aufbau ----------
const C = {
  bgTop: Color.dynamic(new Color("#ffffff"), new Color("#1a1d24")),
  bgBottom: Color.dynamic(new Color("#eef0f4"), new Color("#0f1115")),
  text: Color.dynamic(new Color("#12141a"), new Color("#f2f4f8")),
  muted: Color.dynamic(new Color("#687083"), new Color("#8b93a5")),
  accent: Color.dynamic(new Color("#10b981"), new Color("#34d399")),
};

function addText(stack, str, font, color, lines = 1) {
  const t = stack.addText(str);
  t.font = font;
  t.textColor = color;
  t.lineLimit = lines;
  t.minimumScaleFactor = 0.7;
  return t;
}

function buildWidget(plan, family) {
  const w = new ListWidget();
  const now = new Date();
  const tomorrow = new Date(now); tomorrow.setDate(now.getDate() + 1); tomorrow.setHours(0, 5, 0, 0);
  w.refreshAfterDate = tomorrow;

  if (!plan) {
    w.addText("Plan nicht erreichbar – prüfe appUrl in den Einstellungen.");
    return w;
  }
  const today = workoutFor(plan, now);
  const next = workoutFor(plan, new Date(now.getTime() + 864e5));

  // Sperrbildschirm
  if (family === "accessoryInline") {
    w.addText(today.rest ? "😌 Ruhetag" : `💪 ${today.title}`);
    return w;
  }
  if (family === "accessoryCircular") {
    w.addAccessoryWidgetBackground = true;
    const s = w.addStack(); s.layoutVertically(); s.centerAlignContent();
    const t1 = s.addText(today.rest ? "😌" : "💪"); t1.font = Font.systemFont(18); t1.centerAlignText();
    const n = today.rest ? "Ruhe" : String((today.exercises || []).length) + " Üb.";
    const t2 = s.addText(n); t2.font = Font.boldSystemFont(11); t2.centerAlignText();
    return w;
  }
  if (family === "accessoryRectangular") {
    addText(w, "HEUTE", Font.semiboldSystemFont(11), Color.white());
    addText(w, today.title, Font.boldSystemFont(15), Color.white());
    addText(w, summary(today), Font.systemFont(12), Color.white());
    return w;
  }

  // Home-Bildschirm
  const g = new LinearGradient();
  g.colors = [C.bgTop, C.bgBottom];
  g.locations = [0, 1];
  w.backgroundGradient = g;
  w.setPadding(14, 14, 14, 14);

  addText(w, `${WD[now.getDay()].toUpperCase()} · HEUTE`, Font.semiboldSystemFont(11), C.accent);
  w.addSpacer(4);
  addText(w, today.rest ? "Ruhetag 😌" : today.title, Font.boldSystemFont(family === "small" ? 20 : 22), C.text, 2);
  w.addSpacer(2);
  addText(w, summary(today), Font.systemFont(13), C.muted, 2);

  if (family !== "small" && !today.rest) {
    w.addSpacer(8);
    const max = family === "large" ? 8 : 3;
    (today.exercises || []).slice(0, max).forEach(x => {
      const info = plan.exercises[x.id] || { name: x.id, unit: "" };
      const row = w.addStack();
      row.centerAlignContent();
      addText(row, "• " + info.name, Font.mediumSystemFont(13), C.text);
      row.addSpacer();
      addText(row, `${x.sets}×${x.target}`, Font.semiboldMonospacedSystemFont(12), C.muted);
      w.addSpacer(2);
    });
    const rest = (today.exercises || []).length - max;
    if (rest > 0) addText(w, `+ ${rest} weitere`, Font.systemFont(12), C.muted);
  }

  w.addSpacer();
  if (family === "small") {
    addText(w, `Morgen: ${next.rest ? "Ruhetag" : next.title}`, Font.systemFont(11), C.muted);
  } else {
    const quote = plan.quotes[dayOfYear(now) % plan.quotes.length];
    addText(w, `„${quote}“`, Font.italicSystemFont(12), C.muted, 2);
    if (family === "large") addText(w, `Morgen: ${next.rest ? "Ruhetag" : next.title}`, Font.systemFont(12), C.muted);
  }
  return w;
}

// ---------- Start ----------
const plan = await loadPlan();
if (plan) {
  try { await scheduleReminders(plan); } catch (e) { console.log("Erinnerungen: " + e); }
}

if (config.runsInWidget || config.runsInAccessoryWidget) {
  Script.setWidget(buildWidget(plan, config.widgetFamily));
} else {
  // In der App ausgeführt: Vorschau zeigen
  await buildWidget(plan, "medium").presentMedium();
}
Script.complete();
