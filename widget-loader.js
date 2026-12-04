// Fitness-Widget Loader – einmal in Scriptable einfügen, nie wieder anfassen.
// Lädt das aktuelle Widget automatisch von GitHub (offline: letzte Version).
const SRC = "https://fischeld.github.io/fitness/widget.js";
const fm = FileManager.local();
const cache = fm.joinPath(fm.documentsDirectory(), "fitness-widget-cache.js");
let code = null;
try {
  const r = new Request(SRC + "?t=" + Date.now());
  r.timeoutInterval = 10;
  code = await r.loadString();
  if (!code.includes("ListWidget")) throw new Error("ungültig");
  fm.writeString(cache, code);
} catch (e) {
  if (fm.fileExists(cache)) code = fm.readString(cache);
}
if (!code) throw new Error("Widget konnte nicht geladen werden. Internet prüfen.");
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;
await new AsyncFunction(code)();
