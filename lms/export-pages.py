"""Export the public, browser-local study edition to a new directory."""
import argparse
import json
from pathlib import Path
import re
import shutil

parser = argparse.ArgumentParser()
parser.add_argument("destination", type=Path)
out = parser.parse_args().destination.resolve()
web = Path(__file__).resolve().parent / "web"
out.mkdir(parents=True, exist_ok=False)
(out / ".nojekyll").touch()
for name in ("studio.css", "icon-192.png", "icon-512.png", "manifest.webmanifest", "interviews.js"):
    shutil.copyfile(web / name, out / name)
for source in (web / "img").rglob("*"):
    if not source.is_file() or source.suffix not in {".png", ".jpg", ".ico", ".svg"} and source.name != "LICENSE":
        continue
    dest = out / source.relative_to(web)
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, dest)

def read(name):
    return (web / name).read_text(encoding="utf-8-sig")

def emit(name, text):
    (out / name).write_text(text, encoding="utf-8")

html = read("index.html").replace(">Account</a>", ">On this device</a>")
emit("index.html", html)
emit("sw.js", read("sw.js").replace("journey-study-", "learning-playground-public-"))
js = read("studio.js")
js = js[:js.index("async function api(")] + """
async function api(action, data) {
  if (action === "state") return {user:null};
  const paths = JSON.parse(localStorage.getItem("journey.local.paths") || "[]");
  const items = JSON.parse(localStorage.getItem("journey.local.work") || "[]");
  if (action === "paths") return {paths};
  if (action === "submissions") return {items};
  if (action === "createPath") {
    if (!data.title.trim() || !data.chapters.length) throw Error("Enter a title and add a chapter first.");
    paths.unshift({title:data.title.trim(), chapters:data.chapters});
    localStorage.setItem("journey.local.paths", JSON.stringify(paths));
    return;
  }
  if (action === "submit") {
    items.unshift({chapter:data.chapter, evidence:data.evidence, verdict:"Saved on this device"});
    localStorage.setItem("journey.local.work", JSON.stringify(items));
    return;
  }
  throw Error("This feature requires the connected edition.");
}
""" + js[js.index("async function save(id, patch)"):]
js = js[:js.index("function account() {")] + """
function account() {
  app.innerHTML = '<h1>Study on this device</h1><section class="panel"><h2>No sign-in needed</h2><p>This free study edition saves progress, notes, paths and interview reflections in this browser. Clearing site data removes them. Use the same browser to continue.</p><p>Account sync and instructor review are unavailable here. Avoid entering sensitive information on a shared device.</p><div class="row"><a class="action" href="#report">Progress report</a><a href="#paths">My paths</a><a href="#work">My work</a></div></section>';
}
""" + js[js.index("async function reader("):]
js = re.sub(r'  if \(!user\) \{\s*account\(\);\s*return;\s*\}', '', js)
for old,new in [
    ('user?"My account":"Sign in"', '"On this device"'),
    ('Submissions and instructor feedback','Practice notes saved in this browser'),
    ('if (user) {\n    const evidence', '{\n    const evidence'),
    ('Submit practical work','My practical work'),
    ('Submit for feedback','Save on this device'),
    ('View submissions','View my work'),
    ('Work submitted for instructor review.','Work saved in this browser.'),
    ('Submitted work','My saved work'),
    ('No submissions to show.','Save practical work from a lesson to see it here.'),
    ('if (user)\n    app.insertAdjacentHTML(', 'if (records.length)\n    app.insertAdjacentHTML('),
    ('My submitted work','My saved work'),
]:
    if old not in js:
        raise ValueError(old)
    js = js.replace(old,new)
assert "studio.json" not in js and 'id="auth"' not in js
emit("studio.js", js)
catalog = read("data/catalog.json")
(out / "data/chapters").mkdir(parents=True)
emit("data/catalog.json", catalog)
ids = {ch["id"] for course in json.loads(catalog) for ch in course["chapters"]}
pattern = re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|gh[pousr]_[0-9A-Za-z]{35,}|AKIA[0-9A-Z]{16}|sk-(?:proj-)?[\w-]{39,}|AIza[\w-]{35}")
for key in ids:
    if not re.fullmatch("[a-f0-9]{20}",key):
        raise ValueError(key)
    name = f"data/chapters/{key}.json"
    data = pattern.sub("[REDACTED EXAMPLE]",read(name))
    assert json.loads(data)["html"]
    emit(name,data)
print(f"Exported {len(json.loads(catalog))} courses and {len(ids)} chapters.")
