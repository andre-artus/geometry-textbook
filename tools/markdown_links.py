"""Markdown heading IDs used by the textbook's portable internal links.

Follow the common GitHub-style heading convention: lower case, remove inline
formatting/punctuation, replace spaces with hyphens, and suffix duplicates.
HTML-only IDs deliberately do not count as portable Markdown destinations.
"""
import html
import re
import unicodedata


def without_fences(text):
    result = []
    fence = None
    for line in text.splitlines():
        match = re.match(r"^\s{0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            result.append("")
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
        elif match:
            fence = match[1]
            result.append("")
        else:
            result.append(line)
    return "\n".join(result)


def heading_slug(title):
    title = re.sub(r"!?\[([^\]]+)\]\([^)]+\)", r"\1", title)
    title = html.unescape(re.sub(r"<[^>]+>", "", title))
    title = re.sub(r"[*`~]", "", title).strip().lower()
    title = "".join(c for c in title if c in "-_ " or
                    unicodedata.category(c)[0] in "LNM")
    return title.replace(" ", "-")


def headings(text):
    used = set()
    result = []
    for index, line in enumerate(without_fences(text).splitlines()):
        match = re.match(r"^ {0,3}(#{1,6})[ \t]+(.+?)\s*$", line)
        if not match:
            continue
        title = re.sub(r"[ \t]+#+[ \t]*$", "", match[2])
        base = heading_slug(title)
        slug = base
        suffix = 0
        while slug in used:
            suffix += 1
            slug = f"{base}-{suffix}"
        used.add(slug)
        result.append({"line": index, "level": len(match[1]), "title": title, "id": slug})
    return result


def heading_ids(text):
    return {heading["id"] for heading in headings(text)}
