// Fitness-Widget für Scriptable (wird vom Loader automatisch von GitHub geladen)
// Zeigt nur, welches Workout heute ansteht. Tippen öffnet die Fitness-App direkt bei diesem Workout.

const CONFIG = {
  appUrl: "https://fischeld.github.io/fitness/",
  // "webapp" öffnet die Web-App vom Home-Bildschirm, "safari" öffnet die Seite in Safari (eigene Daten!)
  open: "webapp",
  reminders: [{ h: 17, m: 30 }], // tägliche Erinnerung, z. B. [{ h: 7, m: 30 }, { h: 18, m: 0 }]
};

const fm = FileManager.local();
const dir = fm.documentsDirectory();
const planPath = fm.joinPath(dir, "fitness-plan-cache.json");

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

// Gleiche Logik wie in der App: Small wechselt täglich
const dayNum = d => Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5);
const smallFor = (plan, d) => { const l = plan.sizes.S.workouts; return l[dayNum(d) % l.length]; };
const appLink = wid => {
  const url = CONFIG.appUrl + "?w=" + encodeURIComponent(wid);
  return CONFIG.open === "webapp" ? url.replace(/^https:\/\//, "webapp://") : url;
};

// Aufräumen: Mitteilungen und Zustand der alten Timer-Version entfernen
async function cleanupOld() {
  try {
    const old = fm.joinPath(dir, "fitness-widget-session.json");
    if (fm.fileExists(old)) fm.remove(old);
    const pending = await Notification.allPending();
    const ids = pending.map(n => n.identifier).filter(id => id && id.startsWith("fitness-step-"));
    if (ids.length) await Notification.removePending(ids);
  } catch (e) {}
}

async function scheduleReminders(plan) {
  const PREFIX = "fitness-reminder-";
  const pending = await Notification.allPending();
  const old = pending.map(n => n.identifier).filter(id => id && id.startsWith(PREFIX));
  if (old.length) await Notification.removePending(old);
  const now = new Date();
  for (let i = 0; i < 7; i++) {
    const day = new Date(now); day.setDate(now.getDate() + i);
    const wid = smallFor(plan, day), w = plan.workouts[wid];
    for (const r of CONFIG.reminders) {
      const t = new Date(day); t.setHours(r.h, r.m, 0, 0);
      if (t <= now) continue;
      const n = new Notification();
      n.identifier = PREFIX + t.toISOString();
      n.title = "Starte dein 20-Min-Workout 💪";
      n.body = w.title;
      n.openURL = appLink(wid);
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
};
function txt(stack, s, font, color, lines = 1) {
  const t = stack.addText(s);
  t.font = font; t.textColor = color; t.lineLimit = lines; t.minimumScaleFactor = 0.6;
  return t;
}

function buildWidget(plan, family) {
  const w = new ListWidget();
  const tomorrow = new Date(); tomorrow.setDate(tomorrow.getDate() + 1); tomorrow.setHours(0, 5, 0, 0);
  w.refreshAfterDate = tomorrow;
  if (!plan) { w.addText("Plan nicht erreichbar."); return w; }
  const wid = smallFor(plan, new Date()), wo = plan.workouts[wid];
  const cat = (plan.cats || {})[wo.cat] || { color: "#34d399", emoji: "💪" };
  const col = new Color(cat.color);
  w.url = appLink(wid);

  if (family === "accessoryInline") { w.addText(`Starte dein 20-Min-Workout: ${wo.focus}`); return w; }
  if (family === "accessoryCircular") {
    w.addAccessoryWidgetBackground = true;
    const t = w.addText(cat.emoji); t.font = Font.systemFont(20); t.centerAlignText();
    const u = w.addText("20"); u.font = Font.boldSystemFont(11); u.centerAlignText();
    return w;
  }
  if (family === "accessoryRectangular") {
    txt(w, "Starte dein 20-Min-Workout", Font.semiboldSystemFont(11), Color.white());
    txt(w, wo.title, Font.boldSystemFont(15), Color.white(), 2);
    return w;
  }

  const g = new LinearGradient(); g.colors = [C.bgTop, C.bgBottom]; g.locations = [0, 1];
  w.backgroundGradient = g;
  w.setPadding(16, 16, 16, 16);
  txt(w, "STARTE DEIN 20-MIN-WORKOUT", Font.semiboldSystemFont(family === "small" ? 10 : 12), C.muted);
  w.addSpacer(6);
  const row = w.addStack(); row.centerAlignContent();
  const bar = row.addStack(); bar.size = new Size(5, family === "small" ? 44 : 50); bar.cornerRadius = 3; bar.backgroundColor = col;
  row.addSpacer(10);
  const col2 = row.addStack(); col2.layoutVertically();
  txt(col2, `${cat.emoji} ${wo.cat}`, Font.boldSystemFont(family === "small" ? 13 : 15), col);
  txt(col2, wo.focus, Font.boldSystemFont(family === "small" ? 18 : 22), C.text, 2);
  w.addSpacer();
  if (family !== "small") txt(w, wo.goal, Font.systemFont(12), C.muted, family === "large" ? 4 : 2);
  return w;
}

const plan = await loadPlan();
await cleanupOld();
if (plan) { try { await scheduleReminders(plan); } catch (e) { console.log("Erinnerungen: " + e); } }

if (config.runsInWidget || config.runsInAccessoryWidget) {
  Script.setWidget(buildWidget(plan, config.widgetFamily));
} else if (plan) {
  // In Scriptable gestartet: direkt die App beim heutigen Workout öffnen
  Safari.open(appLink(smallFor(plan, new Date())));
}
Script.complete();
