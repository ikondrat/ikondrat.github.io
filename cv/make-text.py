#!/usr/bin/env python3
"""Writes cv/cv.md, a plain-text copy of the CV for AI agents and other programs.

It reads cv/index.html, so the text version always matches the page.
build.sh runs it after printing the PDF; you can also run it on its own:

    python3 cv/make-text.py
"""

import html
import re
from pathlib import Path

HERE = Path(__file__).parent
SITE = "https://ikondrat.github.io"


def plain(fragment: str) -> str:
    """Returns the visible text of an HTML fragment on one line."""
    without_comments = re.sub(r"<!--.*?-->", " ", fragment, flags=re.S)
    without_tags = re.sub(r"<[^>]+>", " ", without_comments)
    one_line = " ".join(html.unescape(without_tags).split())
    return re.sub(r"\s+([,.;:])(?=\s|$)", r"\1", one_line)


def first(pattern: str, source: str) -> str:
    match = re.search(pattern, source, flags=re.S)
    return match.group(1) if match else ""


def every(pattern: str, source: str) -> list[str]:
    return re.findall(pattern, source, flags=re.S)


def contact_lines(page: str) -> list[str]:
    items = every(r"<li(?![^>]*download)[^>]*>(.*?)</li>", first(r'<ul class="contact">(.*?)</ul>', page))
    return [f"- {plain(item)}" for item in items if plain(item)]


def job_lines(job: str) -> list[str]:
    heading = first(r"<h3>(.*?)</h3>", job)
    company = plain(first(r'<span class="company">(.*?)</span>', heading))
    title = plain(re.sub(r'<span class="company">.*?</span>', "", heading, flags=re.S))
    lines = [f"### {title} — {company}", plain(first(r"<time>(.*?)</time>", job))]
    stack = plain(first(r'<p class="stack">(.*?)</p>', job))
    if stack:
        lines.append(f"Stack: {stack}")
    lines.append("")
    lines += [f"- {plain(item)}" for item in every(r"<li>(.*?)</li>", job)]
    return lines + [""]


def section_lines(section: str) -> list[str]:
    lines = [f"## {plain(first(r'<h2>(.*?)</h2>', section))}", ""]
    jobs = every(r'<article class="job">(.*?)</article>', section)
    if jobs:
        for job in jobs:
            lines += job_lines(job)
        return lines
    rows = re.findall(r"<dt>(.*?)</dt>\s*<dd>(.*?)</dd>", section, flags=re.S)
    if rows:
        return lines + [f"- {plain(label)}: {plain(value)}" for label, value in rows] + [""]
    return lines + [plain(paragraph) for paragraph in every(r"<p>(.*?)</p>", section)] + [""]


def main() -> None:
    page = (HERE / "index.html").read_text(encoding="utf-8")
    lines = [
        f"# {plain(first(r'<h1>(.*?)</h1>', page))}",
        "",
        plain(first(r'<p class="headline">(.*?)</p>', page)),
        "",
        *contact_lines(page),
        "",
    ]
    for section in every(r"<section[^>]*>(.*?)</section>", page):
        lines += section_lines(section)
    lines += [
        "---",
        f"Web version: {SITE}/cv/",
        f"PDF version: {SITE}/cv/cv.pdf",
        f"Selected work: {SITE}/work/",
    ]
    output = HERE / "cv.md"
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
