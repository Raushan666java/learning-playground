"""Build a searchable local catalog from an AI Engineering Journey checkout."""
import argparse
import hashlib
import shutil
import json
import re
from pathlib import Path
import markdown
import yaml

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("journey", type=Path)
args = parser.parse_args()
docs = args.journey / "site/docs/courses"
published = json.loads((args.journey / "site/static/content/manifest.json").read_bytes())
by_path = {(course["id"], chapter["path"]): chapter for course in published["courses"] for chapter in course["chapters"]}
titles = {course["id"]: course["title"] for course in published["courses"]}
out = root / "web/data"
(out / "chapters").mkdir(parents=True, exist_ok=True)
shutil.copytree(args.journey / "site/static/img", root / "web/img", dirs_exist_ok=True)
courses = {}
def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
sources = {}
for path in sorted(docs.rglob("*")):
    if path.suffix not in {".md", ".mdx"}:
        continue
    group, *parts = path.relative_to(docs).parts
    if not parts:
        parts = [group]
        group = "library-guides"
    sources[group, "/".join(parts)] = path
matched = {}
for (group, key), chapter in by_path.items():
    target = group, key
    if target not in sources:
        candidates = [item for item in sources if item[0] == group and Path(item[1]).name == Path(key).name]
        if len(candidates) == 1:
            target = candidates[0]
        else:
            sources[target] = None
    matched[target] = chapter

for (group, key), path in sorted(sources.items()):
    parts = key.split("/")
    source = matched.get((group, key), {})
    if path:
        raw = path.read_text(encoding="utf-8-sig")
    else:
        packed = args.journey / "site/static/content/ch" / (source["id"] + ".json")
        raw = json.loads(packed.read_bytes())["markdown"]
    header = re.match(r"^---\n(.*?)\n---(?:\n|$)", raw, re.S)
    meta = {}
    if header:
        try:
            meta = yaml.safe_load(header[1]) or {}
        except yaml.YAMLError:
            meta = dict(re.findall(r"^(title|slug):\s*(.+)$", header[1], re.M))
        raw = raw[header.end():]
    title = str(meta.get("title") or source.get("title") or Path(key).stem).strip('"')
    cid = hashlib.sha256((group + "/" + key).encode()).hexdigest()[:20]
    quiz = []
    practice = []
    for item in source.get("quiz", []):
        answer = str(item.get("answer", "")).strip().upper()
        options = item.get("options", [])
        if len(answer) == 1 and "A" <= answer <= "Z" and ord(answer)-65 < len(options):
            quiz.append({"prompt": item["q"], "choices": options, "answer": ord(answer)-65})
        else:
            practice.append({"prompt": item["q"], "choices": options})
    slug = str(meta.get("slug") or ("/"+group+"/"+str(Path(key).with_suffix("")).replace("\\","/"))).strip('"')
    url = "https://mangokite.pages.dev/" + slug.strip("/")
    html = markdown.markdown(raw, extensions=["fenced_code","tables","sane_lists"])
    write(out / "chapters" / (cid+".json"), {"html": html, "url": url, "quiz": quiz, "practice": practice})
    course = courses.setdefault(group, {"id": group, "title": titles.get(group, group.replace("-"," ").title()), "chapters":[]})
    course["chapters"].append({"id": cid, "title": title, "section": "/".join(parts[:-1]), "minutes": source.get("minutes") or max(1, len(raw.split())//200), "questions": len(quiz)})
write(out / "catalog.json", list(courses.values()))
print(len(courses), "courses;", sum(len(c["chapters"]) for c in courses.values()), "chapters;",sum(x["questions"] for c in courses.values() for x in c["chapters"]), "graded questions")
