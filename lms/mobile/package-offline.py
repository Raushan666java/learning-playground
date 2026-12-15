import json
import re
import shutil
from pathlib import Path

mobile = Path(__file__).resolve().parent
web = mobile.parent / "web"
output = mobile / "android/phoneAssets/journey"
output.mkdir(parents=True, exist_ok=True)


def read(name):
    return (web / name).read_text(encoding="utf-8-sig")


def write(name, text):
    (output / name).write_text(text, encoding="utf-8")


def replace(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one occurrence of {old!r}")
    return text.replace(old, new)


# Local assets use classic scripts so Android needs no cross-file fetch permissions.
html = replace(read("index.html"), 'type="module" src="studio.js"', 'defer src="studio.js"')
write("index.html", html.replace('<link rel="manifest" href="manifest.webmanifest" />', ''))
shutil.copyfile(web / "studio.css", output / "studio.css")
shutil.copytree(web / "img", output / "img", dirs_exist_ok=True)
catalog = json.loads(read("data/catalog.json"))
write("catalog.js", "document.currentScript.payload=" + json.dumps(catalog, ensure_ascii=False))
(output / "chapters").mkdir(exist_ok=True)
ids = {ch["id"] for course in catalog for ch in course["chapters"]}
pattern = re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|gh[pousr]_[0-9A-Za-z]{35,}|AKIA[0-9A-Z]{16}|sk-(?:proj-)?[\w-]{39,}|AIza[\w-]{35}")
for chapter in ids:
    if not re.fullmatch("[a-f0-9]{20}", chapter):
        raise ValueError(chapter)
    data = json.loads(pattern.sub("[REDACTED EXAMPLE]", read(f"data/chapters/{chapter}.json")))
    write(f"chapters/{chapter}.js", "document.currentScript.payload=" + json.dumps(data, ensure_ascii=False))

interviews = read("interviews.js").replace("export function ", "function ")
entry = read("studio.js")
entry = replace(entry, 'import { interviewHub, loadPractice, practicePlan } from "./interviews.js";', """
const { interviewHub, loadPractice, practicePlan } = (() => {
""" + interviews + """
return { interviewHub, loadPractice, practicePlan };
})();
function bundled(name) {
  return new Promise((resolve, reject) => {
    const script = document.createElement("script");
    script.src = name;
    script.onload = () => {
      const data = script.payload;
      script.remove();
      if (!data) return reject(new Error("Lesson unavailable."));
      resolve({ ok: true, json: async () => data });
    };
    script.onerror = () => { script.remove(); reject(new Error("Lesson unavailable.")); };
    document.head.appendChild(script);
  });
}
""")
entry = replace(entry, 'fetch("data/catalog.json")', 'bundled("catalog.js")')
entry = replace(entry, 'fetch("data/chapters/" + lesson.id + ".json")', 'bundled("chapters/" + lesson.id + ".js")')
entry = entry[:entry.index("async function api(")] + '''async function api(action, data) {
  if (action === "state") return { user: null };
  throw new Error("Online services are disabled in this edition.");
}
''' + entry[entry.index("async function save(id, patch)"):]
entry = replace(entry, 'user?"My account":"Sign in"', '"Offline"')
entry = entry[:entry.index("function account() {")] + """
function account() {
  app.innerHTML = '<h1>Offline library</h1><section class="panel"><p>Lessons, quizzes, interviews and reviews work on this phone. Notes and progress stay on this device. Uninstalling or clearing app storage removes them.</p><p>Account sync, custom paths and instructor feedback require the connected edition. External resources need internet access.</p><a class="action" href="#catalog">Browse courses</a></section>';
}
""" + entry[entry.index("async function reader("):]

entry = entry[:entry.index('if ("serviceWorker" in navigator)')]
write("studio.js", "(async () => {\n" + entry + "\n})();")
print(f"Packaged {len(catalog)} courses and {len(ids)} chapters")
