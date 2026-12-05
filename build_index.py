#!/usr/bin/env python3
"""Builds index.json from every <folder>/theme.json; with --check, only validates (for pull requests)."""
import json, os, re, sys, zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))

# A theme uploaded as a zip (Solanum's Share Theme… without gh, or GitHub's upload page): unpacked into its folder,
# the zip removed. Only entries inside the repository, and a zip that doesn't hold a folder gets one named after it.
for name in sorted(os.listdir(ROOT)):
    if not name.lower().endswith(".zip") or "--check" in sys.argv:
        continue
    path = os.path.join(ROOT, name)
    with zipfile.ZipFile(path) as z:
        entries = [e for e in z.namelist() if not e.startswith("__MACOSX/") and not os.path.basename(e).startswith(".")]
        tops = {e.split("/")[0] for e in entries}
        prefix = "" if len(tops) == 1 and all("/" in e for e in entries) else os.path.splitext(name)[0] + "/"
        for e in entries:
            target = os.path.normpath(os.path.join(ROOT, prefix + e))
            if not target.startswith(ROOT + os.sep) or e.endswith("/"):
                continue
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with z.open(e) as src, open(target, "wb") as dst:
                dst.write(src.read())
    os.remove(path)
    print(f"unpacked {name}")
HEX = re.compile(r"^#[0-9A-Fa-f]{6}([0-9A-Fa-f]{2})?$")
MAX_FILE = 5 * 1024 * 1024
problems, themes = [], []

for folder in sorted(os.listdir(ROOT)):
    path = os.path.join(ROOT, folder)
    if folder.startswith(".") or not os.path.isdir(path):
        continue
    spec = os.path.join(path, "theme.json")
    if not os.path.isfile(spec):
        problems.append(f"{folder}: no theme.json")
        continue
    try:
        t = json.load(open(spec, encoding="utf-8"))
    except Exception as e:
        problems.append(f"{folder}/theme.json: {e}")
        continue
    for key in ("name", "background", "foreground", "ansi"):
        if key not in t:
            problems.append(f"{folder}: theme.json has no {key}")
    if not isinstance(t.get("ansi"), list) or len(t.get("ansi", [])) < 16:
        problems.append(f"{folder}: ansi needs 16 colors")
    for key in ("background", "background2", "foreground", "accent", "chrome", "cursor", "selection"):
        if key in t and not HEX.match(str(t[key])):
            problems.append(f"{folder}: {key} isn't a #RRGGBB color")
    files = sorted(f for f in os.listdir(path) if not f.startswith("."))
    for ref in ("background-image", "icon"):
        v = t.get(ref)
        if v and not str(v).startswith(("planet:", "flower", "none")) and v not in files:
            problems.append(f"{folder}: {ref} {v} isn't in the folder")
    for f in files:
        if os.path.getsize(os.path.join(path, f)) > MAX_FILE:
            problems.append(f"{folder}/{f}: over 5 MB")
    bg = str(t.get("background", "#000000"))
    lum = sum(int(bg[i:i + 2], 16) * w for i, w in ((1, .299), (3, .587), (5, .114))) / 255 if HEX.match(bg) else 0
    themes.append({
        "id": folder, "name": t.get("name", folder), "author": t.get("author", ""), "description": t.get("description", ""),
        "dark": lum < 0.5, "background": t.get("background"), "background2": t.get("background2"), "foreground": t.get("foreground"),
        "accent": t.get("accent"), "ansi": t.get("ansi", [])[:16], "image": t.get("background-image"), "icon": t.get("icon"),
        "files": [f"{folder}/{f}" for f in files],
    })

if problems:
    print("\n".join(problems))
    sys.exit(1)
if "--check" not in sys.argv:
    json.dump({"version": 1, "themes": themes}, open(os.path.join(ROOT, "index.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    open(os.path.join(ROOT, "index.json"), "a").write("\n")
print(f"{len(themes)} themes")
