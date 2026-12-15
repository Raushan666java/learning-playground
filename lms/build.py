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
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    temp.replace(path)
sources = {}
for path in sorted(docs.rglob("*")):
    if path.suffix not in {".md", ".mdx"}:
        continue
    group, *parts = path.relative_to(docs).parts
    if not parts:
        parts = [group]
        group = "library-guides"
    sources[group, "/".join(parts)] = path
# The comprehensive curriculum lives outside the published Docusaurus catalog.
scratch_id = "ai-engineering-from-scratch"
scratch_root = args.journey / "docs" / scratch_id
phase_root = scratch_root / "phases"
phase_titles = {}
for phase in sorted(phase_root.iterdir()):
    if not phase.is_dir() or not re.match(r"^\d{2}-", phase.name):
        continue
    overview = phase / "README.md"
    if overview.is_file():
        heading = re.search(r"^# (.+)$", overview.read_text(encoding="utf-8-sig"), re.M)
        phase_titles[phase.name] = heading[1] if heading else phase.name
        sources[scratch_id, overview.relative_to(scratch_root).as_posix()] = overview
    for lesson in sorted(phase.glob("*/docs/en.md")):
        sources[scratch_id, lesson.relative_to(scratch_root).as_posix()] = lesson
titles[scratch_id] = "AI Engineering from Scratch"

def chapter_order(item):
    group, key = item[0]
    if group == scratch_id:
        parts = key.split("/")
        return group, parts[1], int(parts[-1] != "README.md"), key
    return group, "", int("certificate" in key.lower()), key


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

for (group, key), path in sorted(sources.items(), key=chapter_order):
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
    heading = re.search(r"^#\s+(.+)$", raw, re.M)
    fallback_title = heading[1].strip() if heading else Path(key).stem
    title = str(meta.get("title") or source.get("title") or fallback_title).strip('"')
    section = "/".join(parts[:-1])
    if group == scratch_id:
        section = phase_titles.get(parts[1], parts[1])
        if title.lower() == "en":
            title = parts[-3][3:].replace("-", " ").title()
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
    if group == scratch_id and path.name == "en.md":
        quiz_path = path.parent.parent / "quiz.json"
        if quiz_path.is_file():
            payload = json.loads(quiz_path.read_bytes())
            questions = payload if isinstance(payload, list) else payload["questions"]
            for item in questions:
                choices = item["options"]
                answer = item["correct"]
                prompt = item["question"]
                if not (isinstance(prompt, str) and isinstance(choices, list)
                        and len(choices) >= 2 and all(isinstance(choice, str) for choice in choices)
                        and type(answer) is int and 0 <= answer < len(choices)):
                    raise ValueError(f"Invalid question in {quiz_path}: {prompt}")
                quiz.append({"prompt": prompt, "choices": choices, "answer": answer})

    slug = str(meta.get("slug") or ("/"+group+"/"+str(Path(key).with_suffix("")).replace("\\","/"))).strip('"')
    url = "https://mangokite.pages.dev/" + slug.strip("/")
    if group == scratch_id:
        url = "https://github.com/Raushan666java/ai-engineering-journey/blob/main/docs/" + scratch_id + "/" + key
    html = markdown.markdown(raw, extensions=["fenced_code","tables","sane_lists"])
    def bundle_image(match):
        folder = (args.journey / "docs/assets/images").resolve()
        image = (folder / match[1]).resolve()
        if not image.is_relative_to(folder) or not image.is_file() or image.suffix.lower() not in {".png", ".jpg", ".svg"}:
            return match[0]
        dest = root / "web/img/lessons" / image.relative_to(folder)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(image, dest)
        return 'src="/img/lessons/' + image.relative_to(folder).as_posix() + '"'
    html = re.sub(r'src="https://raw\.githubusercontent\.com/Raushan666java/ai-engineering-journey/main/docs/assets/images/([^"]+)"', bundle_image, html)
    write(out / "chapters" / (cid+".json"), {"html": html, "url": url, "quiz": quiz, "practice": practice})
    course = courses.setdefault(group, {"id": group, "title": titles.get(group, group.replace("-"," ").title()), "chapters":[]})
    course["chapters"].append({"id": cid, "path": key, "title": title, "section": section, "minutes": source.get("minutes") or max(1, len(raw.split())//200), "questions": len(quiz)})
featured = {name: index for index, name in enumerate([
    "learning-how-to-learn-practical", "learning-how-to-learn", scratch_id,
    "ai-agent-engineer", "modern-ai-engineering", "ai-engineering-placement",
])}
catalog = sorted(courses.values(), key=lambda course: (featured.get(course["id"], len(featured)), course["title"].casefold()))
write(out / "catalog.json", catalog)
print(len(courses), "courses;", sum(len(c["chapters"]) for c in courses.values()), "chapters;",sum(x["questions"] for c in courses.values() for x in c["chapters"]), "graded questions")
