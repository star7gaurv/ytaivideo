#!/usr/bin/env python3
"""Build the public docs site from the vault: site_build.py <workdir> -> <workdir>/site.
Needs mkdocs-material (tools/publish_site.sh runs it from its venv)."""
import json, re, shutil, subprocess, sys
from pathlib import Path
from markdown.extensions.toc import slugify

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = [("story", "Story"), ("scenes", "Storyboard specs"), ("shots", "Shot prompts"),
            ("characters", "Characters"), ("locations", "Locations"), ("entities", "Entities"),
            ("prompts", "Prompts"), ("rules", "Rules")]
CSS = """@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;600&display=swap');
:root{--md-text-font:"Noto Sans","Noto Sans Devanagari"}
.md-typeset{line-height:1.8}
.md-typeset h1{font-weight:700;color:var(--md-default-fg-color)}
.md-typeset .action{display:block;opacity:.7}
.md-typeset .admonition.quote{font-size:.8rem}
.md-typeset .md-button--primary{background:#b45309;border-color:#b45309;color:#fff}
"""


def title(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].replace("`", "").strip()
    return path.stem.replace("-", " ").capitalize()


def wikilinks(text, src):
    def sub(m):
        target, _, label = m[1].partition("|")
        target, _, anchor = target.partition("#")
        name = target if target.endswith((".md", ".json")) else target + ".md"
        dest = src.parent / name
        label = label or anchor or (title(dest) if dest.suffix == ".md" and dest.is_file() else Path(target).name)
        if dest.suffix != ".md" or not dest.is_file():
            return label
        if anchor:
            for line in dest.read_text(encoding="utf-8").splitlines():
                head = line.lstrip("#").strip()
                if line.startswith("#") and head.startswith(anchor):
                    name += "#" + slugify(head.replace("`", ""), "-")
                    break
        return f"[{label}]({name})"
    return re.sub(r"\[\[([^\]]+)\]\]", sub, text)


def screenplay(text):
    """Story pages: drop the export metadata, set action in italics and each speaker in a box."""
    out, speaking = [], False
    for para in re.split(r"\n\s*\n", text.strip()):
        cue = re.match(r"([A-Z][A-Z' .\u2019-]*?)((?: ?\([^)]*\))*):\n(.+)", para, re.S)
        if para.startswith(("Source:", "Scene id")):
            continue
        if cue:
            tone = ", ".join(t for t in re.findall(r"\(([^)]*)\)", cue[2]) if t != "V.O.")
            head = cue[1].strip().title().replace("'S", "'s") + (f" · {tone}" if tone else "")
            out.append(f'!!! quote "{head.replace(chr(34), chr(39))}"\n\n    ' + cue[3].replace("\n", "\n    "))
            speaking = True
        elif speaking and re.match(r"[\u0900-\u097f\u201c\"]", para):
            out.append("    " + para.replace("\n", "\n    "))
        else:
            out.append(f"*{para[7:].strip()}*{{ .action }}" if para.startswith("ACTION:") else para)
            speaking = False
    return "\n\n".join(out) + "\n"


def convert(src):
    text = wikilinks(src.read_text(encoding="utf-8"), src)
    if src.parent.name == "story":
        return screenplay(text)
    if src.parent.name == "shots":
        text = re.sub(r"\{\{VO:(.*?)\}\}", r"\1", text, flags=re.S)
        text = re.sub(r"@(?:characters|places|objects)\.(\w+)",
                      lambda m: f"**{m[1].replace('_', ' ').title()}**", text)
    # python-markdown needs a blank line before a list
    return re.sub(r"(?m)^(?![ \t]*(?:[-*]|\d+\.) )(.*\S.*)\n(?=(?:[-*]|\d+\.) )", r"\1\n\n", text)


def build(work):
    docs = work / "docs"
    (docs / "assets").mkdir(parents=True)
    (docs / "assets/extra.css").write_text(CSS)

    def add(src):
        rel = src.relative_to(ROOT)
        rel = rel.with_name("index.md") if rel.name == "README.md" else rel
        out = docs / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(convert(src), encoding="utf-8")
        return {title(src): rel.as_posix()}

    nav, cards = [{"Home": "index.md"}], []
    for prod in sorted(p for p in (ROOT / "productions").iterdir() if p.is_dir()):
        readme = prod / "README.md"
        name = title(readme) if readme.is_file() else prod.name.title()
        base = f"productions/{prod.name}"
        stories = sorted((prod / "story").glob("*.md"))
        shots = sum(len(re.findall(r"(?m)^## S\d+", f.read_text(encoding="utf-8")))
                    for f in (prod / "shots").glob("*.md"))
        items = []
        for folder, label in SECTIONS:
            pages = [add(f) for f in sorted((prod / folder).glob("*.md"))]
            if pages:
                items.append({label: pages})
        items += [add(f) for f in sorted(prod.glob("*.md")) if f != readme]

        rows = []
        for story in stories:
            links = [f"[{lbl}]({d}/{story.name})" for d, lbl in
                     (("story", "Read"), ("shots", "Shots"), ("scenes", "Storyboard"))
                     if (prod / d / story.name).is_file()]
            rows.append(f"| {title(story).replace('|', '/')} | {' · '.join(links)} |")
        about = readme.read_text(encoding="utf-8").split("\n") if readme.is_file() else []
        intro = about[1] if len(about) > 1 else ""
        intro = intro.split(" ScreenWeaver project")[0]
        page = f"# {name}\n\n{intro}\n\n## Scenes\n\n| Scene | Open |\n|---|---|\n" + "\n".join(rows) + "\n"
        (docs / base).mkdir(parents=True, exist_ok=True)
        (docs / base / "index.md").write_text(page, encoding="utf-8")
        nav.append({name: [f"{base}/index.md"] + items})
        cards.append(f"-   ### {name}\n\n    {intro}\n\n    **{len(stories)}** scenes · **{shots}** shots\n\n"
                     f"    [Open the story]({base}/index.md){{ .md-button .md-button--primary }}")

    studio = [add(f) for f in sorted((ROOT / "studio").rglob("*.md"))
              if not {"templates", "skills"} & set(f.parts)]
    nav.append({"Studio": studio})
    (docs / "index.md").write_text(
        "---\nhide:\n  - navigation\n  - toc\n---\n\n# Video Studio\n\nStories, storyboards and production notes.\n\n"
        '<div class="grid cards" markdown>\n\n' + "\n\n".join(cards) + "\n\n</div>\n", encoding="utf-8")

    toggle = lambda scheme, icon, label: {
        "media": f"(prefers-color-scheme: {'light' if scheme == 'default' else 'dark'})", "scheme": scheme,
        "primary": "black", "accent": "amber", "toggle": {"icon": icon, "name": label}}
    config = {  # JSON is valid YAML
        "site_name": "Video Studio", "site_url": "https://ytaivid.star7gaurav.in/",
        "docs_dir": "docs", "site_dir": "site", "nav": nav, "extra_css": ["assets/extra.css"],
        "theme": {"name": "material", "font": {"text": "Noto Sans"},
                  "icon": {"logo": "material/movie-open"},
                  "features": ["navigation.tabs", "navigation.indexes", "navigation.instant",
                               "navigation.top", "navigation.footer", "search.highlight",
                               "search.suggest", "toc.follow"],
                  "palette": [toggle("default", "material/weather-night", "Dark mode"),
                              toggle("slate", "material/weather-sunny", "Light mode")]},
        "plugins": ["search"],
        "markdown_extensions": ["tables", "nl2br", "attr_list", "md_in_html", "admonition",
                                {"toc": {"permalink": True}}, "pymdownx.superfences"],
    }
    (work / "mkdocs.yml").write_text(json.dumps(config, ensure_ascii=False), encoding="utf-8")
    subprocess.run([sys.executable, "-I", "-m", "mkdocs", "build", "-q", "-f", str(work / "mkdocs.yml")], check=True)
    assert (work / "site/index.html").is_file() and (work / "site/productions").is_dir()


if __name__ == "__main__":
    work = Path(sys.argv[1]).resolve()
    shutil.rmtree(work / "docs", ignore_errors=True)
    build(work)
