#!/usr/bin/env python3
"""Shared paths, slugs, card order, and text safety for the encyclopedia."""

from __future__ import annotations

import html
import json
import re
import tarfile
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DOCS = ROOT / "docs"
SITE = ROOT / "site"
TEXTS = ROOT / "texts" / "public-domain"
HOUSE = ROOT / "house-writings"
PACKETS = ROOT / "packets"

RIGHTS_ORDER = ("public-domain", "copyrighted", "unclear", "house-original")
MAX_TEXT_BYTES = 50 * 1024 * 1024

SUITS = ("Wands", "Cups", "Swords", "Disks")
RANKS = (
    "Ace",
    "2",
    "3",
    "4",
    "5",
    "6",
    "7",
    "8",
    "9",
    "10",
    "Knight",
    "Queen",
    "Prince",
    "Princess",
)

MAJOR_RE = re.compile(r"^(0|[IVXL]+)\s*(?:·|-)\s+(.+)$")
MINOR_RE = re.compile(
    r"^(Ace|2|3|4|5|6|7|8|9|10|Knight|Queen|Prince|Princess) of "
    r"(Wands|Cups|Swords|Disks)(?:\s*(?:·|-)\s+(.+))?$"
)

# Repeated graphic phrasing. A single anatomical or literary use does not trip this.
_GRAPHIC_RE = re.compile(
    r"\b(?:blowjobs?|handjobs?|cumshots?|deepthroats?|gangbangs?|bukkake|"
    r"his cock|her cunt|she moaned|he moaned|fucked her|fucked him)\b",
    re.IGNORECASE,
)
_FRENCH_GRAPHIC_RE = re.compile(
    r"\b(?:foutre|enculer|enculée|enculé|branlette)\b",
    re.IGNORECASE,
)
_GIUFFRE_RE = re.compile(r"giuffre", re.IGNORECASE)
_EPSTEIN_RE = re.compile(r"epstein", re.IGNORECASE)
_ALLEGATION_RE = re.compile(
    r"giuffre|underage|traffick|sex\s+slave|lolita\s+express",
    re.IGNORECASE,
)


def load_json(path: Path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def save_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(obj, ensure_ascii=False, indent=1)
    path.write_text(text + "\n", encoding="utf-8")


def slugify(value: str) -> str:
    text = unicodedata.normalize("NFKD", value)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text or "untitled"


def sort_key(value: str) -> str:
    text = unicodedata.normalize("NFKD", value or "")
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return text.casefold()


def roman_to_int(numeral: str) -> int:
    if numeral == "0":
        return 0
    values = {"I": 1, "V": 5, "X": 10, "L": 50}
    total = 0
    previous = 0
    for char in reversed(numeral):
        value = values[char]
        if value < previous:
            total -= value
        else:
            total += value
            previous = value
    return total


def classify_card(card: str) -> tuple:
    """Return a sort key and a section name for a Thoth card label."""
    major = MAJOR_RE.match(card.strip())
    if major:
        number = roman_to_int(major.group(1))
        return ("major", number, 0, card)
    minor = MINOR_RE.match(card.strip())
    if minor:
        rank, suit, _epithet = minor.groups()
        return ("minor", SUITS.index(suit), RANKS.index(rank), card)
    return ("other", 99, 99, card)


def card_section(card: str) -> str:
    kind, first, _second, _label = classify_card(card)
    if kind == "major":
        return "Major Arcana"
    if kind == "minor":
        return SUITS[first]
    return "Other cards"


def md_escape(value: object) -> str:
    if value is None:
        return ""
    text = html.unescape(str(value))
    text = text.replace("\r", " ").replace("\n", " ")
    text = re.sub(r"\s+", " ", text).strip()
    text = text.replace("\\", "\\\\")
    for char in ("*", "_", "`", "[", "]", "<", ">"):
        text = text.replace(char, "\\" + char)
    return text


def display_title(record: dict) -> str:
    raw = re.sub(r"\s+", " ", html.unescape(record.get("title") or "")).strip()
    base = Path(record.get("file_path") or "untitled").name
    letters = re.findall(r"[A-Za-z\u00C0-\u024F]", raw)
    if len(letters) < 4 or raw.casefold() in {"google", "universityof"}:
        return base
    return raw


def house_rel(record: dict) -> str | None:
    staged = record.get("staged_path") or ""
    marker = "house-writings/"
    index = staged.find(marker)
    if index == -1:
        return None
    return staged[index:]


def explicit_score(text: str) -> int:
    return len(_GRAPHIC_RE.findall(text)) + len(_FRENCH_GRAPHIC_RE.findall(text))


def is_explicit(text: str) -> bool:
    return explicit_score(text) >= 8


def minsky_disallowed(text: str) -> bool:
    """True when a Minsky shelf text carries the allegation this archive omits."""
    if _GIUFFRE_RE.search(text):
        return True
    if _EPSTEIN_RE.search(text) and _ALLEGATION_RE.search(text):
        return True
    return False


def recompute_figure_counts(figures: list, catalog: list) -> None:
    by_figure: dict[str, list] = {}
    for record in catalog:
        by_figure.setdefault(record["figure"], []).append(record)
    known = {figure["name"] for figure in figures}
    missing_names = sorted(set(by_figure) - known)
    if missing_names:
        raise SystemExit(
            "catalog.json names figures that are not in figures.json: "
            + ", ".join(missing_names)
        )
    for figure in figures:
        records = by_figure.get(figure["name"], [])
        counts = Counter(record["rights"] for record in records)
        unknown = sorted(set(counts) - set(RIGHTS_ORDER))
        if unknown:
            raise SystemExit(
                f"{figure['name']} has unknown rights values: {', '.join(unknown)}"
            )
        figure["source_text_count"] = sum(
            1 for record in records if record.get("kind") == "source"
        )
        figure["house_writing_count"] = sum(
            1 for record in records if record.get("kind") == "house-writing"
        )
        figure["text_count"] = len(records)
        order = list((figure.get("rights_counts") or {}))
        for key in RIGHTS_ORDER:
            if key not in order:
                order.append(key)
        figure["rights_counts"] = {key: counts[key] for key in order if counts[key]}


def safe_extract_house_tar(tar_path: Path, dest: Path) -> int:
    """Extract a tar whose members all live under house-writings/."""
    count = 0
    with tarfile.open(tar_path) as tar:
        members = []
        for member in tar.getmembers():
            parts = Path(member.name).parts
            if member.name.startswith("/") or ".." in parts:
                raise SystemExit(f"unsafe path in {tar_path.name}: {member.name}")
            if member.name not in {"house-writings", "house-writings/"} and not (
                member.name.startswith("house-writings/")
            ):
                raise SystemExit(
                    f"{tar_path.name} member is outside house-writings/: {member.name}"
                )
            members.append(member)
            if member.isfile():
                count += 1
        tar.extractall(dest, members=members, filter="data")
    return count
