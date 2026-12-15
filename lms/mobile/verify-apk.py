"""Check that the ARM64 package contains the offline reader and every imported lesson."""
import json
from pathlib import Path
from zipfile import ZipFile

mobile = Path(__file__).resolve().parent
root = "assets/journey/"
prefix = b"document.currentScript.payload="


def payload(apk, filename):
    script = apk.read(root + filename)
    if not script.startswith(prefix):
        raise ValueError(f"Unexpected asset format: {filename}")
    return json.loads(script[len(prefix):])


with ZipFile(mobile / "dist/Journey-Studio-ARM64.apk") as apk:
    bad_file = apk.testzip()
    if bad_file:
        raise ValueError(f"Corrupt file: {bad_file}")
    if b"file:///android_asset/journey/index.html" not in apk.read("assets/index.android.bundle"):
        raise ValueError("Offline entry point missing")
    for filename in ("index.html", "studio.js", "studio.css"):
        if not apk.read(root + filename):
            raise ValueError(f"Empty file: {filename}")
    apk.getinfo("lib/arm64-v8a/libreactnative.so")
    courses = payload(apk, "catalog.js")
    expected = json.loads((mobile.parent / "web/data/catalog.json").read_text(encoding="utf-8"))
    if courses != expected or not courses:
        raise ValueError("Course catalog missing or outdated")
    ids = {lesson["id"] for course in courses for lesson in course["chapters"]}
    for key in ids:
        lesson = payload(apk, f"chapters/{key}.js")
        if not lesson["html"]:
            raise ValueError(f"Empty chapter: {key}")
    print(f"Verified ARM64 package with {len(courses)} courses and {len(ids)} chapters")
