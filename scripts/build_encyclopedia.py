#!/usr/bin/env python3
"""Regenerate the encyclopedia pages and build the static site.

Reads data/catalog.json, data/figures.json, data/missing.json, the
house-writings/ tree, and data/fetch-report.json when it exists.
Writes docs/ and then runs MkDocs. Public-domain files are hard-linked
into the built site so the pages can open them.

Usage:
    python3 scripts/build_encyclopedia.py
    python3 scripts/build_encyclopedia.py --pages-only
"""

from __future__ import annotations

import argparse
import hashlib
import html
import os
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from house_common import (  # noqa: E402
    DATA,
    DOCS,
    HOUSE,
    RIGHTS_ORDER,
    ROOT,
    SITE,
    SUITS,
    card_section,
    classify_card,
    display_title,
    house_rel,
    load_json,
    md_escape,
    minsky_disallowed,
    slugify,
    sort_key,
)

RECORD_RE = re.compile(r"<!-- record:(\d{5}) -->")
HOUSE_RE = re.compile(r"<!-- house:(\d{5}) -->")
MISSING_RE = re.compile(r"<!-- missing:(\d{5}) -->")
GIUFFRE_RE = re.compile(r"giuffre", re.IGNORECASE)


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not text.endswith("\n"):
        text += "\n"
    path.write_text(text, encoding="utf-8")


def rel_href(from_file: Path, to_file: Path) -> str:
    return Path(os.path.relpath(to_file, start=from_file.parent)).as_posix()


def md_href(label: str, href: str) -> str:
    safe = href.replace(" ", "%20").replace(">", "%3E")
    return f"[{md_escape(label)}](<{safe}>)"


def external_link(label: str, url: str | None) -> str | None:
    if not url or not str(url).startswith(("http://", "https://")):
        return None
    return md_href(label, str(url))


def reset_docs() -> None:
    if DOCS.exists():
        shutil.rmtree(DOCS)
    DOCS.mkdir(parents=True)


def load_report() -> dict[str, dict]:
    path = DATA / "fetch-report.json"
    if not path.is_file():
        return {}
    return {item["sha256"]: item for item in load_json(path)}


def blocked_shas(catalog: list) -> set[str]:
    """House-original records whose bytes are also an unclear or copyrighted record."""
    closed = {
        record["sha256"]
        for record in catalog
        if record.get("rights") in {"unclear", "copyrighted"}
    }
    return {
        record["sha256"]
        for record in catalog
        if record.get("rights") == "house-original" and record["sha256"] in closed
    }


def remove_blocked_files(catalog: list) -> list[str]:
    blocked = blocked_shas(catalog)
    removed = []
    if not blocked or not HOUSE.exists():
        return removed
    for path in sorted(HOUSE.rglob("*")):
        if not path.is_file():
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest in blocked:
            rel = path.relative_to(ROOT).as_posix()
            path.unlink()
            removed.append(rel)
    return removed


GITHUB_PAGES = False
GITHUB_BLOB = "https://github.com/drewarrowood/house-encyclopedia/blob/main/"


def text_href(from_file: Path, rel: str) -> str:
    """Link a public-domain file. Pages links to GitHub; a local build links to the copied file."""
    if GITHUB_PAGES:
        return GITHUB_BLOB + rel.lstrip("/")
    return rel_href(from_file, ROOT / rel)


def stored_rel(record: dict, report: dict) -> str | None:
    item = report.get(record["sha256"])
    if not item or item.get("status") != "stored":
        return None
    rel = item.get("stored_path")
    if rel and (ROOT / rel).is_file():
        return rel
    return None


def fetch_note(record: dict, report: dict) -> str:
    if record.get("rights") != "public-domain":
        return ""
    item = report.get(record["sha256"])
    if item is None:
        if not record.get("refetch_url"):
            return "No refetch URL. This entry is a catalog citation."
        return "This public-domain text has not been fetched yet."
    note = item.get("note") or item.get("status") or ""
    if item.get("status") == "stored":
        if item.get("sha256_match"):
            return "Fetched SHA-256 matches the cataloged file."
        return (
            "Fetched SHA-256 does not match the cataloged file. "
            "The stored text is the copy that the refetch URL returned, and the file header records both hashes."
        )
    return note


def shelf_name(record: dict) -> str:
    return Path(record.get("file_path") or "").name


def house_page_for(src_rel: str) -> str:
    path = Path(src_rel)
    if path.suffix.lower() == ".md":
        return src_rel
    return str(path.with_name(path.name + ".md"))


def citation_lines(record: dict, index: int, from_file: Path, report: dict, blocked: set[str]) -> list[str]:
    title = md_escape(display_title(record))
    meta = []
    if record.get("author"):
        meta.append(md_escape(record["author"]))
    if record.get("date"):
        meta.append(md_escape(record["date"]))
    if record.get("edition"):
        meta.append("edition " + md_escape(record["edition"]))
    marker = f"<!-- record:{index:05d} -->"
    if record.get("rights") == "house-original":
        marker += f" <!-- house:{index:05d} -->"
    line = f"- {marker} **{title}**"
    if meta:
        line += " — " + ", ".join(meta)
    line += "."
    links = []
    source = external_link("Source", record.get("source_url"))
    refetch = external_link("Refetch", record.get("refetch_url"))
    if source:
        links.append(source)
    if refetch and record.get("refetch_url") != record.get("source_url"):
        links.append(refetch)
    rights = record.get("rights")
    if rights == "public-domain":
        rel = stored_rel(record, report)
        if rel:
            links.append(md_href("Read text", text_href(from_file, rel)))
    if rights == "house-original" and record["sha256"] not in blocked:
        src_rel = house_rel(record)
        if src_rel and (ROOT / src_rel).is_file():
            page = DOCS / house_page_for(src_rel)
            links.append(md_href("Read writing", rel_href(from_file, page)))
    if links:
        line += " " + " ".join(links) + "."
    lines = [line]
    details = []
    filename = shelf_name(record)
    shown = display_title(record)
    if filename and filename != shown:
        details.append(f"Shelf file: {md_escape(filename)}.")
    note = fetch_note(record, report)
    if note and rights == "public-domain":
        details.append(md_escape(note))
    if rights == "house-original" and record["sha256"] in blocked:
        details.append(
            "Text not included. The same file is also cataloged as unclear or copyrighted, so this repository keeps the citation only."
        )
    elif rights in {"copyrighted", "unclear"}:
        details.append("Citation only. The text is not in this repository.")
    basis = (record.get("rights_basis") or "").strip()
    if basis:
        details.append("Rights basis: " + md_escape(basis))
    for detail in details:
        lines.append(f"    - {detail}")
    return lines


def add_credit(text: str, credit: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if 0 < end < 2000 and ":" in text[4:end]:
            split = end + len("\n---\n")
            return text[:split] + "\n" + credit + "\n" + text[split:]
    return credit + "\n" + text


def write_house_pages(catalog: list, figures: dict, blocked: set[str]) -> None:
    for index, record in enumerate(catalog):
        if record.get("rights") != "house-original" or record["sha256"] in blocked:
            continue
        src_rel = house_rel(record)
        if not src_rel:
            raise SystemExit(f"house writing has no staged_path: {record.get('title')}")
        source = ROOT / src_rel
        if not source.is_file():
            raise SystemExit(f"missing house writing file: {src_rel}")
        figure = figures[record["figure"]]
        credit = (
            f"> House writing, credited to the working likeness of {record['figure']} "
            f"({figure['card']}). The likeness wrote it for the house. "
            f"It is separate from the historical works on the source shelf.\n"
        )
        body = source.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n")
        page = DOCS / house_page_for(src_rel)
        write_text(page, add_credit(body, credit))


def write_figure_pages(catalog, figures, missing, report, blocked, slugs) -> None:
    by_figure = defaultdict(list)
    for index, record in enumerate(catalog):
        by_figure[record["figure"]].append((index, record))
    missing_by = defaultdict(list)
    for index, item in enumerate(missing):
        missing_by[item["figure"]].append((index, item))
    for figure in figures:
        name = figure["name"]
        slug = slugs[name]
        path = DOCS / "figures" / f"{slug}.md"
        card = figure["card"]
        lines = [
            f"# {name}",
            "",
            f"**Card:** {md_href(card, rel_href(path, DOCS / 'indexes' / 'by-card.md') + '#' + slugify(card))}",
            "",
            md_escape(figure.get("description") or ""),
            "",
            "## Source shelf",
            "",
        ]
        records = by_figure.get(name, [])
        sources = [(i, r) for i, r in records if r.get("kind") == "source" or r.get("rights") != "house-original"]
        # A record is either a source text or a house writing. Keep sources by rights.
        sources = [(i, r) for i, r in records if r.get("rights") != "house-original"]
        if not sources:
            lines.append("No source texts are cataloged on this shelf.")
            lines.append("")
        else:
            for rights, heading in (
                ("public-domain", "Public domain"),
                ("copyrighted", "Copyrighted"),
                ("unclear", "Unclear"),
            ):
                group = [(i, r) for i, r in sources if r.get("rights") == rights]
                if not group:
                    continue
                lines.append(f"### {heading}")
                lines.append("")
                if rights != "public-domain":
                    lines.append("Citation and source link only. The text is not in this repository.")
                    lines.append("")
                for index, record in group:
                    lines.extend(citation_lines(record, index, path, report, blocked))
                lines.append("")
        lines.append("## House writings")
        lines.append("")
        writings = [(i, r) for i, r in records if r.get("rights") == "house-original"]
        if not writings:
            lines.append("No house writings are cataloged for this likeness.")
            lines.append("")
        else:
            lines.append(
                "These were written by the working likeness, for the house. "
                "They are not historical works by the person named above."
            )
            lines.append("")
            for index, record in sorted(writings, key=lambda pair: ((pair[1].get("date") or "9999"), sort_key(display_title(pair[1])))):
                lines.extend(citation_lines(record, index, path, report, blocked))
            lines.append("")
        lines.append("## Missing")
        lines.append("")
        gaps = missing_by.get(name, [])
        if not gaps:
            lines.append("Nothing is listed as missing for this figure.")
            lines.append("")
        else:
            lines.append("Works the shelf notes as not yet fetched.")
            lines.append("")
            for index, item in gaps:
                lines.append(f"- <!-- missing:{index:05d} --> {md_escape(item.get('work') or 'Untitled note')}")
            lines.append("")
        write_text(path, "\n".join(lines))


def write_by_figure(figures, missing, slugs) -> None:
    path = DOCS / "indexes" / "by-figure.md"
    missing_counts = defaultdict(int)
    for item in missing:
        missing_counts[item["figure"]] += 1
    lines = [
        "# By figure",
        "",
        "Fifty-six working likenesses, each holding one Thoth card. "
        "The count of source texts is the reading shelf. House writings are by the likeness.",
        "",
    ]
    for figure in sorted(figures, key=lambda item: sort_key(item["name"])):
        slug = slugs[figure["name"]]
        rights = figure.get("rights_counts") or {}
        bits = [
            f"{figure.get('source_text_count', 0)} source texts",
            f"{figure.get('house_writing_count', 0)} house writings",
        ]
        if missing_counts[figure["name"]]:
            bits.append(f"{missing_counts[figure['name']]} missing")
        pd = rights.get("public-domain", 0)
        if pd:
            bits.append(f"{pd} public-domain")
        lines.append(
            f"- {md_href(figure['name'], rel_href(path, DOCS / 'figures' / f'{slug}.md'))}"
            f" — {md_escape(figure['card'])}. " + ", ".join(bits) + "."
        )
    write_text(path, "\n".join(lines))


def write_by_card(figures, slugs) -> None:
    path = DOCS / "indexes" / "by-card.md"
    grouped = defaultdict(list)
    for figure in figures:
        grouped[figure["card"]].append(figure)
    cards = sorted(grouped, key=lambda card: classify_card(card))
    lines = [
        "# By card",
        "",
        "The house uses the Thoth deck. Majors come first, then the suits in deck order: "
        "Wands, Cups, Swords, Disks. Within a suit the order is Ace through Ten, "
        "then Knight, Queen, Prince, and Princess.",
        "",
    ]
    current = None
    for card in cards:
        section = card_section(card)
        if section != current:
            if section == "Major Arcana":
                lines.append("## Major Arcana")
            elif section in SUITS:
                lines.append(f"## {section}")
            else:
                lines.append("## Other cards")
            lines.append("")
            current = section
        lines.append(f"### {card} {{#{slugify(card)}}}")
        lines.append("")
        for figure in sorted(grouped[card], key=lambda item: sort_key(item["name"])):
            slug = slugs[figure["name"]]
            lines.append(
                f"- {md_href(figure['name'], rel_href(path, DOCS / 'figures' / f'{slug}.md'))}. "
                f"{md_escape(figure.get('description') or '')}"
            )
        lines.append("")
    write_text(path, "\n".join(lines))


def author_name(record: dict) -> str:
    author = re.sub(r"\s+", " ", (record.get("author") or "")).strip()
    return author or "Unknown author"


def letter_filename(letter: str) -> str:
    return "other" if letter == "#" else letter


def letter_bucket(author: str) -> str:
    if author == "Unknown author":
        return "#"
    for char in author:
        if char.isalpha():
            base = unicodedata_letter(char)
            if base:
                return base.upper()
    return "#"


def unicodedata_letter(char: str) -> str:
    import unicodedata

    text = unicodedata.normalize("NFKD", char)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.strip()
    if text and text[0].isalpha():
        return text[0]
    return ""


def write_by_work_with_links(catalog, slugs, report, blocked) -> None:
    """Author index with the same record coverage as the rights index, plus text links."""
    buckets = defaultdict(lambda: defaultdict(list))
    for index, record in enumerate(catalog):
        author = author_name(record)
        buckets[letter_bucket(author)][author].append((index, record))
    index_path = DOCS / "indexes" / "works" / "index.md"
    letters = sorted(buckets, key=lambda item: (item == "#", item))
    index_lines = [
        "# By work and author",
        "",
        "Every catalog record appears once, under the author string in the catalog. "
        "A blank author is filed as Unknown author. Public-domain entries link to the "
        "stored text when this repository has one. Copyrighted and unclear entries are citations.",
        "",
    ]
    for letter in letters:
        count = sum(len(items) for items in buckets[letter].values())
        label = "Unknown and other" if letter == "#" else letter
        index_lines.append(
            f"- {md_href(f'{label} ({count})', rel_href(index_path, DOCS / 'indexes' / 'works' / f'{letter_filename(letter)}.md'))}"
        )
    write_text(index_path, "\n".join(index_lines))
    for letter in letters:
        path = DOCS / "indexes" / "works" / f"{letter_filename(letter)}.md"
        title = "Unknown author and other" if letter == "#" else f"Authors: {letter}"
        lines = [f"# {title}", ""]
        for author in sorted(buckets[letter], key=sort_key):
            lines.append(f"## {md_escape(author)}")
            lines.append("")
            items = sorted(buckets[letter][author], key=lambda pair: sort_key(display_title(pair[1])))
            for index, record in items:
                lines.extend(work_line(record, index, path, slugs, report, blocked))
            lines.append("")
        write_text(path, "\n".join(lines))


def work_line(record, index, path, slugs, report, blocked) -> list[str]:
    figure_href = rel_href(path, DOCS / "figures" / f"{slugs[record['figure']]}.md")
    bits = []
    if record.get("date"):
        bits.append(md_escape(record["date"]))
    bits.append(md_escape(record.get("rights") or ""))
    bits.append(md_href(record["figure"], figure_href))
    links = []
    if record.get("rights") == "public-domain":
        rel = stored_rel(record, report)
        if rel:
            links.append(md_href("Read text", text_href(path, rel)))
    if record.get("rights") == "house-original" and record["sha256"] not in blocked:
        src_rel = house_rel(record)
        if src_rel and (ROOT / src_rel).is_file():
            links.append(md_href("Read writing", rel_href(path, DOCS / house_page_for(src_rel))))
    source = external_link("Source", record.get("source_url"))
    if source and record.get("rights") != "house-original":
        links.append(source)
    line = f"- <!-- record:{index:05d} --> **{md_escape(display_title(record))}** — " + ", ".join(bits) + "."
    if links:
        line += " " + " ".join(links) + "."
    return [line]


def write_by_rights(catalog, slugs, report, blocked) -> None:
    intro = {
        "public-domain": (
            "Public domain",
            "These records are marked public-domain in the catalog. "
            "Where a text file is in the repository, the entry links to it and says whether the "
            "fetched SHA-256 matches the catalog. Where it is not, the entry says why and stays a citation.",
        ),
        "copyrighted": (
            "Copyrighted",
            "Citation and source link only. Full text is not in this repository.",
        ),
        "unclear": (
            "Unclear",
            "Rights are not established. Citation and source link only. Full text is not in this repository.",
        ),
        "house-original": (
            "House original",
            "Written by a working likeness. The text is in this repository unless the same bytes "
            "are also cataloged as unclear or copyrighted.",
        ),
    }
    index_path = DOCS / "indexes" / "rights" / "index.md"
    index_lines = [
        "# By rights",
        "",
        "Every catalog record appears on exactly one of these four pages.",
        "",
    ]
    for rights in RIGHTS_ORDER:
        count = sum(1 for record in catalog if record.get("rights") == rights)
        title, _blurb = intro[rights]
        index_lines.append(
            f"- {md_href(f'{title} ({count})', rel_href(index_path, DOCS / 'indexes' / 'rights' / f'{rights}.md'))}"
        )
    write_text(index_path, "\n".join(index_lines))
    for rights in RIGHTS_ORDER:
        path = DOCS / "indexes" / "rights" / f"{rights}.md"
        title, blurb = intro[rights]
        lines = [f"# {title}", "", blurb, ""]
        for index, record in enumerate(catalog):
            if record.get("rights") != rights:
                continue
            figure_href = rel_href(path, DOCS / "figures" / f"{slugs[record['figure']]}.md")
            # Reuse the figure citation, then add the figure link on the first bullet.
            chunk = citation_lines(record, index, path, report, blocked)
            chunk[0] = chunk[0] + " Shelf: " + md_href(record["figure"], figure_href) + "."
            lines.extend(chunk)
        lines.append("")
        write_text(path, "\n".join(lines))


def write_house_index(catalog, figures, blocked, slugs) -> None:
    path = DOCS / "indexes" / "house-writings.md"
    by_figure = defaultdict(list)
    dated = []
    for index, record in enumerate(catalog):
        if record.get("rights") != "house-original":
            continue
        by_figure[record["figure"]].append((index, record))
        dated.append((index, record))
    lines = [
        "# House writings",
        "",
        "Writings by the working likenesses, credited to the likeness rather than to the historical person. "
        "The first list is by likeness. The second is by date.",
        "",
        "## By likeness",
        "",
    ]
    for figure in sorted(figures, key=lambda item: sort_key(item["name"])):
        items = by_figure.get(figure["name"], [])
        if not items:
            continue
        slug = slugs[figure["name"]]
        lines.append(
            f"### {md_href(figure['name'], rel_href(path, DOCS / 'figures' / f'{slug}.md'))} ({figure['card']})"
        )
        lines.append("")
        for index, record in sorted(items, key=lambda pair: ((pair[1].get("date") or "9999"), sort_key(display_title(pair[1])))):
            lines.extend(house_index_line(record, index, path, blocked))
        lines.append("")
    lines.append("## By date")
    lines.append("")
    for index, record in sorted(dated, key=lambda pair: ((pair[1].get("date") or "9999"), sort_key(pair[1]["figure"]), sort_key(display_title(pair[1])))):
        when = record.get("date") or "undated"
        lines.append(
            f"- {md_escape(when)} — {md_escape(record['figure'])}: **{md_escape(display_title(record))}**."
        )
    write_text(path, "\n".join(lines))


def house_index_line(record, index, path, blocked) -> list[str]:
    when = md_escape(record.get("date") or "undated")
    title = md_escape(display_title(record))
    if record["sha256"] in blocked:
        return [
            f"- <!-- house:{index:05d} --> {when} — **{title}**. Text not included: the same file is also cataloged as unclear or copyrighted.",
        ]
    src_rel = house_rel(record)
    if not src_rel or not (ROOT / src_rel).is_file():
        return [f"- <!-- house:{index:05d} --> {when} — **{title}**. File missing from house-writings/."]
    href = rel_href(path, DOCS / house_page_for(src_rel))
    return [f"- <!-- house:{index:05d} --> {when} — {md_href(display_title(record), href)}."]


def write_papers_index(catalog, figures, blocked, slugs) -> None:
    """One page that links every house paper and writing, newest first."""
    path = DOCS / "indexes" / "papers.md"
    house = [(i, r) for i, r in enumerate(catalog) if r.get("rights") == "house-original"]
    new = [(i, r) for i, r in house if r.get("paper")]
    lines = [
        "# All papers",
        "",
        "Every paper and house writing in this library, with a link to each one. "
        "The first lists are the documents added since the library was last published on 15 December 2026, "
        "grouped by the set they came from. Where a document is published on its own site, the entry links there too. "
        "The full list of house writings follows, newest first, and then by likeness.",
        "",
    ]
    sets = []
    for i, r in new:
        name = r.get("paper_set") or "New papers"
        if name not in sets:
            sets.append(name)
    for name in sets:
        lines.append(f"## {md_escape(name)}")
        lines.append("")
        rows = [(i, r) for i, r in new if (r.get("paper_set") or "New papers") == name]
        for i, r in sorted(rows, key=lambda pair: (sort_key(pair[1]["figure"]), sort_key(display_title(pair[1])))):
            lines.extend(paper_line(r, i, path, blocked, slugs))
        lines.append("")
    lines.append("## All house writings, newest first")
    lines.append("")
    ordered = sorted(house, key=lambda pair: (sort_key(pair[1]["figure"]), sort_key(display_title(pair[1]))))
    ordered = sorted(ordered, key=lambda pair: pair[1].get("date") or "", reverse=True)
    for i, r in ordered:
        lines.extend(paper_line(r, i, path, blocked, slugs))
    lines.append("")
    lines.append("## By likeness")
    lines.append("")
    lines.append(f"The same writings grouped by likeness are on the {md_href('House writings', 'house-writings.md')} page.")
    lines.append("")
    write_text(path, "\n".join(lines))


def paper_line(record, index, path, blocked, slugs) -> list[str]:
    when = md_escape(record.get("date") or "undated")
    fig = record["figure"]
    fig_link = md_href(fig, rel_href(path, DOCS / "figures" / f"{slugs[fig]}.md"))
    title = display_title(record)
    marker = f"<!-- paper:{index:05d} -->"
    if record["sha256"] in blocked:
        return [f"- {marker} {when} — {fig_link}: **{md_escape(title)}**. Text not included: the same file is also cataloged as unclear or copyrighted."]
    src_rel = house_rel(record)
    links = []
    if src_rel and (ROOT / src_rel).is_file():
        links.append(md_href(title, rel_href(path, DOCS / house_page_for(src_rel))))
        label = links.pop()
    else:
        label = f"**{md_escape(title)}**"
    if record.get("published_url"):
        links.append(external_link("published page", record["published_url"]))
    for item in record.get("published_links") or []:
        links.append(external_link(item["label"], item["url"]))
    tail = (" " + ", ".join(x for x in links if x)) if links else ""
    return [f"- {marker} {when} — {fig_link}: {label}.{tail}"]


def write_missing(missing, slugs) -> None:
    path = DOCS / "indexes" / "missing.md"
    lines = [
        "# Missing",
        "",
        "Works a shelf notes as not yet fetched. The note is the shelf's own wording.",
        "",
    ]
    by_figure = defaultdict(list)
    for index, item in enumerate(missing):
        by_figure[item["figure"]].append((index, item))
    for name in sorted(by_figure, key=sort_key):
        slug = slugs.get(name)
        if slug:
            lines.append(f"## {md_href(name, rel_href(path, DOCS / 'figures' / f'{slug}.md'))}")
        else:
            lines.append(f"## {md_escape(name)}")
        lines.append("")
        for index, item in by_figure[name]:
            lines.append(f"- <!-- missing:{index:05d} --> {md_escape(item.get('work') or '')}")
        lines.append("")
    write_text(path, "\n".join(lines))


def write_fetch_status(catalog, report) -> None:
    path = DOCS / "indexes" / "fetch-status.md"
    public = [record for record in catalog if record.get("rights") == "public-domain"]
    lines = [
        "# Fetch status",
        "",
        "Public-domain records only. Copyrighted and unclear texts are never fetched.",
        "",
    ]
    if not report:
        lines.append("No fetch report is in `data/fetch-report.json` yet. Run `python3 scripts/fetch_public_domain.py`.")
        write_text(path, "\n".join(lines))
        return
    counts = defaultdict(int)
    matches = 0
    for record in public:
        item = report.get(record["sha256"])
        status = item.get("status") if item else "unreported"
        counts[status] += 1
        if item and item.get("status") == "stored" and item.get("sha256_match"):
            matches += 1
    lines.append(f"Public-domain records: {len(public)}.")
    lines.append("")
    lines.append(f"Stored in the repository: {counts['stored']}.")
    lines.append("")
    lines.append(f"Stored copies whose raw SHA-256 matches the catalog: {matches}.")
    lines.append("")
    lines.append("The file header on each stored text records the catalog hash, the fetched hash, the source URL, the edition, the rights basis, and the fetch date.")
    lines.append("")
    lines.append("## Counts")
    lines.append("")
    for status in sorted(counts):
        lines.append(f"- {status}: {counts[status]}")
    lines.append("")
    lines.append("## Not stored")
    lines.append("")
    lines.append("These public-domain records remain citations. The note is the fetcher's reason.")
    lines.append("")
    for record in public:
        item = report.get(record["sha256"]) or {}
        if item.get("status") == "stored":
            continue
        lines.append(
            f"- **{md_escape(display_title(record))}** ({md_escape(record['figure'])}). "
            f"{md_escape(item.get('note') or item.get('status') or 'unreported')}"
        )
    write_text(path, "\n".join(lines))


def write_directory_css() -> None:
    css = """
.house-lead { max-width: 42rem; margin: 0 0 1.25rem; font-size: 1.05rem; }
.house-counts {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(8.2rem, 1fr));
  gap: 0.65rem;
  margin: 0 0 1.25rem;
}
.house-count {
  display: flex;
  flex-direction: column;
  gap: 0.15rem;
  padding: 0.75rem 0.85rem;
  border: 1px solid var(--md-default-fg-color--lightest);
  border-radius: 0.6rem;
  text-decoration: none;
  color: inherit;
}
.house-count strong { font-size: 1.35rem; line-height: 1.1; }
.house-count span { font-size: 0.78rem; color: var(--md-default-fg-color--light); }
.house-entries { display: flex; flex-wrap: wrap; gap: 0.45rem; margin: 0 0 1.5rem; }
.house-entries a {
  padding: 0.4rem 0.75rem;
  border-radius: 999px;
  border: 1px solid var(--md-accent-fg-color);
  text-decoration: none;
}
.house-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(15.5rem, 1fr));
  gap: 0.6rem;
  margin: 0.4rem 0 1.5rem;
}
.house-card {
  display: flex;
  flex-direction: column;
  gap: 0.15rem;
  padding: 0.75rem 0.9rem;
  border-radius: 0.55rem;
  border: 1px solid var(--md-default-fg-color--lightest);
  text-decoration: none;
  color: inherit;
}
.house-card:hover, .house-count:hover { border-color: var(--md-accent-fg-color); }
.house-card-name { font-size: 0.75rem; letter-spacing: 0.01em; color: var(--md-default-fg-color--light); }
.house-card-figure { font-size: 1.05rem; font-weight: 650; }
.house-card-meta { font-size: 0.75rem; color: var(--md-default-fg-color--light); }
@media (max-width: 30rem) {
  .house-grid { grid-template-columns: 1fr; }
  .house-count strong { font-size: 1.2rem; }
}
"""
    write_text(DOCS / "stylesheets" / "directory.css", css.strip() + "\n")


def _card_html(figure: dict, slugs: dict) -> str:
    slug = slugs[figure["name"]]
    sources = figure.get("source_text_count", 0)
    writings = figure.get("house_writing_count", 0)
    return (
        f'<a class="house-card" href="figures/{html.escape(slug)}.html">'
        f'<span class="house-card-name">{html.escape(figure["card"])}</span>'
        f'<span class="house-card-figure">{html.escape(figure["name"])}</span>'
        f'<span class="house-card-meta">{sources} sources · {writings} writings</span>'
        f"</a>"
    )


def write_home(catalog, figures, missing, report, slugs) -> None:
    from collections import Counter

    write_directory_css()
    counts = Counter(record["rights"] for record in catalog)
    stored = sum(1 for item in report.values() if item.get("status") == "stored")
    sections = ("Major Arcana",) + SUITS
    grouped = {name: [] for name in sections}
    for figure in figures:
        section = card_section(figure["card"])
        grouped.setdefault(section, []).append(figure)
    for items in grouped.values():
        items.sort(key=lambda figure: classify_card(figure["card"]) + (sort_key(figure["name"]),))

    text_where = (
        "Public-domain texts open in the GitHub repository. House writings are read here."
        if GITHUB_PAGES
        else "Public-domain texts are included with this site. House writings are read here."
    )
    parts = [
        "# The Writings of the House",
        "",
        '<p class="house-lead">The house is Drew Arrowood\'s set of AI working likenesses of historical figures. '
        "Each likeness holds one Thoth card. This is the directory of that shelf: the card, the figure, "
        "and the way into the books, the house writings, and the notes still marked missing. "
        f"{html.escape(text_where)}</p>",
        "",
        '<div class="house-counts">',
        f'<a class="house-count" href="indexes/by-figure.html"><strong>{len(figures)}</strong><span>Figures</span></a>',
        f'<a class="house-count" href="indexes/works/index.html"><strong>{len(catalog)}</strong><span>Catalog records</span></a>',
        f'<a class="house-count" href="indexes/rights/public-domain.html"><strong>{counts["public-domain"]}</strong><span>Public domain</span></a>',
        f'<a class="house-count" href="indexes/house-writings.html"><strong>{counts["house-original"]}</strong><span>House writings</span></a>',
        f'<a class="house-count" href="indexes/missing.html"><strong>{len(missing)}</strong><span>Missing notes</span></a>',
        f'<a class="house-count" href="indexes/fetch-status.html"><strong>{stored}</strong><span>Texts fetched</span></a>',
        "</div>",
        "",
        '<nav class="house-entries" aria-label="Indexes">',
        '<a href="indexes/works/index.html">Author index</a>',
        '<a href="indexes/rights/index.html">Rights index</a>',
        '<a href="indexes/house-writings.html">House writings</a>',
        '<a href="indexes/papers.html">All papers</a>',
        '<a href="indexes/missing.html">Missing notes</a>',
        '<a href="indexes/by-card.html">Full card index</a>',
        '<a href="about.html">About this shelf</a>',
        "</nav>",
        "",
    ]
    for name in sections:
        items = grouped.get(name) or []
        if not items:
            continue
        parts.append(f"## {name}")
        parts.append("")
        parts.append('<div class="house-grid">')
        parts.append("".join(_card_html(figure, slugs) for figure in items))
        parts.append("</div>")
        parts.append("")
    if grouped.get("Other cards"):
        parts.append("## Other cards")
        parts.append("")
        parts.append('<div class="house-grid">')
        parts.append("".join(_card_html(figure, slugs) for figure in grouped["Other cards"]))
        parts.append("</div>")
        parts.append("")
    write_text(DOCS / "index.md", "\n".join(parts))


def write_about() -> None:
    text = """# About this shelf

## What is published

`data/catalog.json` is the list of records. `data/figures.json` is the roll of card-holding likenesses. `data/missing.json` is the list of works the shelves still mark as unfetched. The pages in this site are generated from those files.

Public-domain texts that could be fetched live in `texts/public-domain/`, with a provenance header: source URL, edition, rights basis, both SHA-256 hashes, and the fetch date. House writings live in `house-writings/`, credited to the likeness.

## Rights

- **Public domain.** The text is included when a refetch URL returned a copy this archive could keep. Files at or above 50 MB are left as citations. A hash that does not match the cataloged file is recorded in the header and on the entry.
- **Copyrighted.** Citation and link only.
- **Unclear.** Citation and link only. Founders Online files are unclear because the editorial apparatus is copyrighted. Wittgenstein Nachlass transcriptions are unclear. Perseus and First1KGreek files that are included are public-domain texts in an encoding the catalog describes as CC BY-SA; the file header repeats that basis.
- **House original.** Included and credited to the working likeness.

Two Wittgenstein Project editions were staged both as unclear sources and as house writings (the same bytes). Those files are not kept. Both catalog records remain, as citations. They are the 1933 letter to the editor of *Mind* and the *Lecture on Ethics*.

The catalog's public-domain mark rests on Project Gutenberg, Wikisource, publication before 1931, U.S. government works, and ancient texts, as recorded in each record's rights basis. Jonathan Bennett's 2017 Leibniz translations and a 2011 Solinas essay are marked copyrighted.

No single license covers the repository. Each text keeps the rights named on its record.

## Left out, by category

Before this catalog was built, some material was set aside. Counts only:

- Sexually explicit source texts: 222, plus explicit works that were never entered in the catalog.
- Items about living private persons: 1.
- House writings whose author is not one of these card-holding likenesses: 3.
- Working apparatus rather than a finished writing: 2.
- Sexually explicit house writings removed: 0.

Credentials, private logs, prompts, and drafts were not staged. Poll replies, room briefs, and wants lists are not writings.

## Rebuild

From the repository root, with Python 3.11 or newer:

```bash
python3 -m pip install -r requirements.txt
python3 scripts/build_encyclopedia.py
```

That rewrites `docs/` and builds `site/`. Open `site/index.html`, or serve the `site/` directory with any static host. The search index loads when the site is served over HTTP.

PDF extraction during a fetch uses the system package `poppler-utils` (`pdftotext`). The site build does not need it once the texts are on disk.

To fetch or refresh public-domain texts:

```bash
python3 scripts/fetch_public_domain.py
python3 scripts/build_encyclopedia.py
```

To add a figure, see `packets/README.md`.

```bash
python3 scripts/merge_packet.py packets/<name>
```
"""
    write_text(DOCS / "about.md", text)


def yaml_quote(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def write_mkdocs(figures, slugs) -> None:
    letters = sorted(
        path.stem
        for path in (DOCS / "indexes" / "works").glob("*.md")
        if path.stem not in {"index"}
    )
    lines = [
        "site_name: The Writings of the House",
        "site_description: The reading shelves and house writings of Drew Arrowood's card-holding likenesses.",
        "site_url: https://drewarrowood.github.io/house-encyclopedia/",
        "repo_url: https://github.com/drewarrowood/house-encyclopedia",
        "repo_name: drewarrowood/house-encyclopedia",
        "docs_dir: docs",
        "site_dir: site",
        "use_directory_urls: false",
        "extra_css:",
        "  - stylesheets/directory.css",
        "strict: false",
        "theme:",
        "  name: material",
        "  palette:",
        "    - media: \"(prefers-color-scheme: light)\"",
        "      scheme: default",
        "      primary: brown",
        "      accent: deep orange",
        "      toggle:",
        "        icon: material/weather-night",
        "        name: Dark mode",
        "    - media: \"(prefers-color-scheme: dark)\"",
        "      scheme: slate",
        "      primary: brown",
        "      accent: deep orange",
        "      toggle:",
        "        icon: material/weather-sunny",
        "        name: Light mode",
        "  features:",
        "    - navigation.tracking",
        "    - navigation.top",
        "    - search.suggest",
        "    - search.highlight",
        "    - toc.follow",
        "  icon:",
        "    repo: fontawesome/solid/book",
        "copyright: Each text keeps the rights named on its page.",
        "markdown_extensions:",
        "  - toc:",
        "      permalink: true",
        "  - tables",
        "  - attr_list",
        "  - admonition",
        "  - pymdownx.details",
        "  - pymdownx.superfences",
        "plugins:",
        "  - search",
        "validation:",
        "  nav:",
        "    omitted_files: ignore",
        "  links:",
        "    not_found: ignore",
        "    absolute_links: ignore",
        "    unrecognized_links: ignore",
        "    anchors: ignore",
        "nav:",
        "  - Home: index.md",
        "  - By figure: indexes/by-figure.md",
        "  - By card: indexes/by-card.md",
        "  - Figures:",
    ]
    for figure in sorted(figures, key=lambda item: sort_key(item["name"])):
        slug = slugs[figure["name"]]
        lines.append(f"      - {yaml_quote(figure['name'])}: figures/{slug}.md")
    lines.append("  - By author:")
    lines.append("      - Index: indexes/works/index.md")
    for letter in letters:
        label = "Unknown" if letter == "other" else letter
        lines.append(f"      - {yaml_quote(label)}: indexes/works/{letter}.md")
    lines.extend(
        [
            "  - By rights:",
            "      - Index: indexes/rights/index.md",
            "      - Public domain: indexes/rights/public-domain.md",
            "      - Copyrighted: indexes/rights/copyrighted.md",
            "      - Unclear: indexes/rights/unclear.md",
            "      - House original: indexes/rights/house-original.md",
            "  - House writings: indexes/house-writings.md",
            "  - All papers: indexes/papers.md",
            "  - Missing: indexes/missing.md",
            "  - Fetch status: indexes/fetch-status.md",
            "  - About: about.md",
            "",
        ]
    )
    write_text(ROOT / "mkdocs.yml", "\n".join(lines))


def mirror_texts() -> None:
    source = ROOT / "texts" / "public-domain"
    if not source.exists():
        return
    destination = SITE / "texts" / "public-domain"
    if destination.exists():
        shutil.rmtree(destination)
    for dirpath, _dirnames, filenames in os.walk(source):
        relative = Path(dirpath).relative_to(source)
        target = destination / relative
        target.mkdir(parents=True, exist_ok=True)
        for name in filenames:
            os.link(Path(dirpath) / name, target / name)


def fix_text_hrefs() -> None:
    if not SITE.exists():
        return
    pattern = re.compile(r"""href=(["'])(?:\.\./)*texts/public-domain/""")
    for html_path in SITE.rglob("*.html"):
        depth = len(html_path.relative_to(SITE).parts) - 1
        prefix = "../" * depth + "texts/public-domain/"
        text = html_path.read_text(encoding="utf-8")
        updated = pattern.sub(lambda match: f"href={match.group(1)}{prefix}", text)
        if updated != text:
            html_path.write_text(updated, encoding="utf-8")


def verify(catalog, figures, missing, blocked, slugs) -> None:
    rights_ids = set()
    for path in (DOCS / "indexes" / "rights").glob("*.md"):
        if path.name == "index.md":
            continue
        rights_ids.update(RECORD_RE.findall(path.read_text(encoding="utf-8")))
    work_ids = set()
    for path in (DOCS / "indexes" / "works").glob("*.md"):
        work_ids.update(RECORD_RE.findall(path.read_text(encoding="utf-8")))
    figure_ids = set()
    house_on_figures = set()
    missing_on_figures = []
    for figure in figures:
        path = DOCS / "figures" / f"{slugs[figure['name']]}.md"
        if not path.is_file():
            raise SystemExit(f"missing figure page: {figure['name']}")
        text = path.read_text(encoding="utf-8")
        figure_ids.update(RECORD_RE.findall(text))
        house_on_figures.update(HOUSE_RE.findall(text))
        missing_on_figures.extend(MISSING_RE.findall(text))
        if figure["name"] == "Marvin Minsky" and minsky_disallowed(text):
            raise SystemExit("Minsky figure page trips the content rule")
    expected = {f"{index:05d}" for index in range(len(catalog))}
    if rights_ids != expected:
        raise SystemExit(
            f"rights index record coverage is {len(rights_ids)} of {len(expected)}"
        )
    if work_ids != expected:
        raise SystemExit(f"author index record coverage is {len(work_ids)} of {len(expected)}")
    if figure_ids != expected:
        raise SystemExit(f"figure pages record coverage is {len(figure_ids)} of {len(expected)}")
    house_expected = {
        f"{index:05d}"
        for index, record in enumerate(catalog)
        if record.get("rights") == "house-original"
    }
    house_index = HOUSE_RE.findall((DOCS / "indexes" / "house-writings.md").read_text(encoding="utf-8"))
    if set(house_index) != house_expected or len(house_index) != len(house_expected):
        raise SystemExit("house-writings index does not list every house-original record")
    if house_on_figures != house_expected:
        raise SystemExit("figure pages do not list every house writing")
    missing_expected = {f"{index:05d}" for index in range(len(missing))}
    missing_index = set(MISSING_RE.findall((DOCS / "indexes" / "missing.md").read_text(encoding="utf-8")))
    if missing_index != missing_expected:
        raise SystemExit("missing index is incomplete")
    if set(missing_on_figures) != missing_expected or len(missing_on_figures) != len(missing_expected):
        raise SystemExit("figure pages do not list every missing note")
    for index, record in enumerate(catalog):
        if record.get("rights") != "house-original" or record["sha256"] in blocked:
            continue
        src_rel = house_rel(record)
        if not src_rel or not (ROOT / src_rel).is_file():
            raise SystemExit(f"house file missing for record {index}")
        page = DOCS / house_page_for(src_rel)
        if not page.is_file():
            raise SystemExit(f"house page missing: {page}")
    for path in HOUSE.rglob("*"):
        if not path.is_file():
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest in blocked:
            raise SystemExit(f"blocked house file still on disk: {path}")
    text_root = ROOT / "texts" / "public-domain"
    pd_shas = {
        record["sha256"]
        for record in catalog
        if record.get("rights") == "public-domain"
    }
    if text_root.exists():
        for path in text_root.rglob("*.txt"):
            header = path.read_text(encoding="utf-8", errors="replace").split("END PROVENANCE", 1)[0]
            match = re.search(r"Catalog SHA-256: ([0-9a-f]{64})", header)
            if not match or match.group(1) not in pd_shas:
                raise SystemExit(f"stored text is not a public-domain catalog record: {path}")
            if "Rights: public-domain" not in header:
                raise SystemExit(f"stored text missing rights header: {path}")
    corpus = "\n".join(
        path.read_text(encoding="utf-8", errors="replace")
        for path in list(DOCS.rglob("*.md")) + list(HOUSE.rglob("*"))
        if path.is_file()
    )
    if GIUFFRE_RE.search(corpus):
        raise SystemExit("disallowed name found in generated pages or house writings")
    minsky_blob = []
    minsky_slug = slugs.get("Marvin Minsky")
    if minsky_slug:
        page = DOCS / "figures" / f"{minsky_slug}.md"
        if page.is_file():
            minsky_blob.append(page.read_text(encoding="utf-8"))
    for path in (DOCS / "house-writings").rglob("*"):
        if "marvin-minsky" in path.as_posix() and path.is_file():
            minsky_blob.append(path.read_text(encoding="utf-8", errors="replace"))
    if minsky_disallowed("\n".join(minsky_blob)):
        raise SystemExit("Minsky pages trip the content rule")


def build(pages_only: bool, github_pages: bool = False) -> None:
    global GITHUB_PAGES
    GITHUB_PAGES = github_pages
    catalog = load_json(DATA / "catalog.json")
    figures = load_json(DATA / "figures.json")
    missing = load_json(DATA / "missing.json")
    report = load_report()
    removed = remove_blocked_files(catalog)
    if removed:
        print("removed blocked house files:")
        for rel in removed:
            print(f"  {rel}")
    blocked = blocked_shas(catalog)
    slugs = {}
    for figure in figures:
        slug = slugify(figure["name"])
        if slug in slugs.values():
            raise SystemExit(f"slug collision: {slug}")
        slugs[figure["name"]] = slug
    figure_by_name = {figure["name"]: figure for figure in figures}
    reset_docs()
    write_house_pages(catalog, figure_by_name, blocked)
    write_figure_pages(catalog, figures, missing, report, blocked, slugs)
    write_by_figure(figures, missing, slugs)
    write_by_card(figures, slugs)
    write_by_work_with_links(catalog, slugs, report, blocked)
    write_by_rights(catalog, slugs, report, blocked)
    write_house_index(catalog, figures, blocked, slugs)
    write_papers_index(catalog, figures, blocked, slugs)
    write_missing(missing, slugs)
    write_fetch_status(catalog, report)
    write_home(catalog, figures, missing, report, slugs)
    write_about()
    write_mkdocs(figures, slugs)
    verify(catalog, figures, missing, blocked, slugs)
    print(f"pages verified: {len(figures)} figures, {len(catalog)} records, {len(missing)} missing")
    if pages_only:
        print("pages only; skipped MkDocs")
        return
    subprocess.run(
        [sys.executable, "-m", "mkdocs", "build", "--clean"],
        cwd=ROOT,
        check=True,
    )
    if github_pages:
        print("GitHub Pages build: public-domain texts link to the repository and are not copied into the site")
    else:
        mirror_texts()
        fix_text_hrefs()
    print(f"site built at {SITE}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the house encyclopedia site.")
    parser.add_argument("--pages-only", action="store_true", help="write docs/ and stop before MkDocs")
    parser.add_argument(
        "--github-pages",
        action="store_true",
        help="link public-domain texts to GitHub instead of copying them into the site",
    )
    args = parser.parse_args()
    build(args.pages_only, args.github_pages)


if __name__ == "__main__":
    main()
