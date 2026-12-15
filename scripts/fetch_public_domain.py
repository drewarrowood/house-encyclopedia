#!/usr/bin/env python3
"""Fetch public-domain texts listed in data/catalog.json.

Only records with rights "public-domain" and a refetch URL are requested.
Copyrighted and unclear records are never downloaded. Each stored file gets a
provenance header. The catalog SHA-256 is compared to the raw response and
the result is written to data/fetch-report.json.

Files larger than 50 MB are not stored. A response whose SHA-256 does not
match is still stored when it looks like the work itself. Homepages, license
pages, and other URLs that are not the cataloged text are recorded and left
as citations.

Usage:
    python3 scripts/fetch_public_domain.py
    python3 scripts/fetch_public_domain.py --force
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import zipfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlparse, urlsplit, urlunsplit
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parent))

from house_common import (  # noqa: E402
    DATA,
    MAX_TEXT_BYTES,
    TEXTS,
    explicit_score,
    is_explicit,
    load_json,
    minsky_disallowed,
    save_json,
    slugify,
)

USER_AGENT = "WritingsOfTheHouse/1.0 (public-domain encyclopedia; educational archive)"
HEADERS = {
    "User-Agent": USER_AGENT,
    "Accept": "text/plain, text/html, application/xhtml+xml, application/pdf, */*",
    "Accept-Encoding": "identity",
}
# These hosts are not the cataloged book. A SHA-256 match would still be kept.
DENY_NETLOCS = {
    "www.reportlab.com",
    "reportlab.com",
    "creativecommons.org",
    "www.creativecommons.org",
    "ogp.me",
    "www.nature.com",
    "nature.com",
    "books.google.com",
    "www.google.com",
    "google.com",
}
WORKERS = 8
HOST_LIMIT = 2


class Oversize(Exception):
    pass


@dataclass
class Download:
    ok: bool
    status: str
    note: str = ""
    path: Path | None = None
    sha256: str | None = None
    content_type: str = ""
    final_url: str = ""
    nbytes: int = 0
    temps: list = field(default_factory=list)


class TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.skip = 0

    def handle_starttag(self, tag, attrs) -> None:
        if tag in {"script", "style", "noscript", "svg", "head"}:
            self.skip += 1
        if tag in {"p", "br", "div", "li", "tr", "h1", "h2", "h3", "h4", "blockquote", "section"}:
            self.parts.append("\n")

    def handle_endtag(self, tag) -> None:
        if tag in {"script", "style", "noscript", "svg", "head"} and self.skip:
            self.skip -= 1
        if tag in {"p", "div", "li", "tr", "h1", "h2", "h3", "h4", "blockquote", "section"}:
            self.parts.append("\n")

    def handle_data(self, data) -> None:
        if self.skip == 0:
            self.parts.append(data)


def html_to_text(markup: str) -> str:
    parser = TextExtractor()
    try:
        parser.feed(markup)
        parser.close()
    except Exception:
        return ""
    return normalize_ws("".join(parser.parts))


def normalize_ws(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def charset_from(content_type: str, raw: bytes) -> str | None:
    match = re.search(r"charset=[\"']?([\w.-]+)", content_type or "", re.IGNORECASE)
    if match:
        return match.group(1)
    head = raw[:4000].decode("ascii", "replace")
    match = re.search(r"charset=[\"']?([\w.-]+)", head, re.IGNORECASE)
    if match:
        return match.group(1)
    return None


def decode_bytes(raw: bytes, content_type: str) -> tuple[str, str]:
    preferred = charset_from(content_type, raw)
    tried = []
    for encoding in (preferred, "utf-8-sig", "utf-8", "cp1252", "latin-1"):
        if not encoding or encoding in tried:
            continue
        tried.append(encoding)
        try:
            return raw.decode(encoding), encoding
        except (UnicodeDecodeError, LookupError):
            continue
    return raw.decode("utf-8", "replace"), "utf-8-replace"


def iri_to_uri(url: str) -> str:
    """Percent-encode a refetch URL so urllib can send it as ASCII."""
    parts = urlsplit(url.strip())
    host = parts.hostname or ""
    try:
        host = host.encode("idna").decode("ascii")
    except Exception:
        host = host.encode("ascii", "ignore").decode("ascii")
    netloc = host
    if parts.port:
        netloc = f"{netloc}:{parts.port}"
    if parts.username:
        auth = quote(parts.username, safe="")
        if parts.password:
            auth += ":" + quote(parts.password, safe="")
        netloc = f"{auth}@{netloc}"
    path = quote(parts.path, safe="/%")
    query = quote(parts.query, safe="=&%+/?:@")
    return urlunsplit((parts.scheme, netloc, path, query, ""))


def valid_url(url: str) -> bool:
    if not url or any(ch.isspace() for ch in url):
        return False
    parsed = urlparse(url)
    return parsed.scheme in {"http", "https"} and "." in (parsed.netloc or "")


def header_value(value: object) -> str:
    text = re.sub(r"\s+", " ", "" if value is None else str(value)).strip()
    return text or "(not recorded)"


def provenance(record: dict, fetched_sha: str, match: bool, form: str, note: str, encoding: str) -> str:
    lines = [
        "HOUSE ENCYCLOPEDIA PROVENANCE",
        f"Title: {header_value(record.get('title'))}",
        f"Author: {header_value(record.get('author'))}",
        f"Figure: {header_value(record.get('figure'))}",
        f"Card: {header_value(record.get('card'))}",
        f"Date: {header_value(record.get('date'))}",
        f"Edition: {header_value(record.get('edition'))}",
        f"Source URL: {header_value(record.get('source_url'))}",
        f"Refetch URL: {header_value(record.get('refetch_url'))}",
        "Rights: public-domain",
        f"Rights basis: {header_value(record.get('rights_basis'))}",
        f"Catalog SHA-256: {record['sha256']}",
        f"Fetched SHA-256: {fetched_sha or '(none)'}",
        f"SHA-256 match: {'yes' if match else 'no'}",
        f"Fetch date: {date.today().isoformat()}",
        f"Stored form: {form}",
        f"Encoding: {encoding}",
        f"Note: {header_value(note)}",
        "END PROVENANCE",
        "",
    ]
    return "\n".join(lines)


def head_length(url: str) -> int | None:
    request = Request(iri_to_uri(url), method="HEAD", headers=HEADERS)
    try:
        with urlopen(request, timeout=30) as response:
            length = response.headers.get("Content-Length")
            if length and length.isdigit():
                return int(length)
    except Exception:
        return None
    return None


def download_to_temp(url: str) -> Download:
    length = head_length(url)
    if length is not None and length > MAX_TEXT_BYTES:
        return Download(ok=False, status="oversize", note=f"content-length {length}", final_url=url)
    request = Request(iri_to_uri(url), headers=HEADERS)
    try:
        response = urlopen(request, timeout=180)
    except HTTPError as exc:
        return Download(ok=False, status="failed", note=f"HTTP {exc.code}", final_url=url)
    except URLError as exc:
        return Download(ok=False, status="failed", note=f"URL error: {exc.reason}", final_url=url)
    with response:
        content_type = response.headers.get("Content-Type", "")
        final_url = response.geturl()
        advertised = response.headers.get("Content-Length")
        if advertised and advertised.isdigit() and int(advertised) > MAX_TEXT_BYTES:
            return Download(
                ok=False,
                status="oversize",
                note=f"content-length {advertised}",
                content_type=content_type,
                final_url=final_url,
            )
        handle, name = tempfile.mkstemp(prefix="house-fetch-")
        digest = hashlib.sha256()
        total = 0
        try:
            with os.fdopen(handle, "wb") as out:
                while True:
                    chunk = response.read(256 * 1024)
                    if not chunk:
                        break
                    total += len(chunk)
                    if total > MAX_TEXT_BYTES:
                        raise Oversize()
                    digest.update(chunk)
                    out.write(chunk)
        except Oversize:
            os.unlink(name)
            return Download(
                ok=False,
                status="oversize",
                note="response exceeded 50 MB",
                content_type=content_type,
                final_url=final_url,
                nbytes=total,
            )
        except Exception as exc:
            if os.path.exists(name):
                os.unlink(name)
            return Download(ok=False, status="failed", note=f"{type(exc).__name__}: {exc}", final_url=final_url)
    return Download(
        ok=True,
        status="ok",
        path=Path(name),
        sha256=digest.hexdigest(),
        content_type=content_type,
        final_url=final_url,
        nbytes=total,
    )


def fetch_url(url: str, limits: dict[str, threading.Semaphore]) -> Download:
    host = urlparse(url).netloc.lower()
    last_note = "failed"
    with limits[host]:
        time.sleep(0.1)
        for attempt in range(4):
            result = download_to_temp(url)
            if result.status != "failed":
                return result
            last_note = result.note
            time.sleep(min(20, 1.5 ** attempt))
        return Download(ok=False, status="failed", note=last_note, final_url=url)


def epub_text(archive: zipfile.ZipFile) -> str:
    names = [
        name
        for name in archive.namelist()
        if name.lower().endswith((".xhtml", ".html", ".htm")) and not name.startswith("META-INF/")
    ]
    parts = []
    for name in sorted(names):
        raw = archive.read(name)
        text, _encoding = decode_bytes(raw, "")
        parts.append(html_to_text(text))
    return normalize_ws("\n\n".join(part for part in parts if part))


def zip_text(path: Path) -> tuple[str | None, str]:
    try:
        archive = zipfile.ZipFile(path)
    except zipfile.BadZipFile:
        return None, "not a zip file"
    with archive:
        names = archive.namelist()
        if "mimetype" in names and archive.read("mimetype").strip() == b"application/epub+zip":
            return epub_text(archive), "text extracted from EPUB"
        infos = [info for info in archive.infolist() if not info.is_dir()]
        if sum(info.file_size for info in infos) > MAX_TEXT_BYTES:
            return None, "zip uncompressed size exceeds 50 MB"
        parts = []
        for info in infos:
            lower = info.filename.lower()
            if not lower.endswith((".txt", ".md", ".html", ".htm", ".xml")):
                continue
            raw = archive.read(info)
            text, _encoding = decode_bytes(raw, "")
            if lower.endswith((".html", ".htm", ".xml")):
                text = html_to_text(text)
            parts.append(text)
        if not parts:
            return None, "zip contains no text files"
        return normalize_ws("\n\n".join(parts)), "text extracted from zip"


def pdf_text(path: Path) -> tuple[str | None, str]:
    if shutil.which("pdftotext") is None:
        return None, "pdftotext is not installed"
    try:
        completed = subprocess.run(
            ["pdftotext", "-q", "-enc", "UTF-8", "-layout", str(path), "-"],
            check=False,
            capture_output=True,
            timeout=180,
        )
    except subprocess.TimeoutExpired:
        return None, "pdftotext timed out"
    if completed.returncode != 0:
        err = completed.stderr.decode("utf-8", "replace")[:300]
        return None, f"pdftotext failed: {err}"
    text, _encoding = decode_bytes(completed.stdout, "charset=utf-8")
    return normalize_ws(text), "text extracted from PDF"


def body_from_download(download: Download) -> tuple[str | None, str, str]:
    """Return text, stored-form label, encoding."""
    assert download.path is not None
    raw = download.path.read_bytes()
    content_type = (download.content_type or "").lower()
    if raw.startswith(b"%PDF") or "application/pdf" in content_type:
        text, form = pdf_text(download.path)
        return text, form, "utf-8"
    if raw[:20].find(b"DJVU") != -1 or raw[:20].find(b"DJVM") != -1:
        return None, "DjVu binary was not converted", ""
    if raw.startswith(b"PK\x03\x04"):
        text, form = zip_text(download.path)
        return text, form, "utf-8"
    text, encoding = decode_bytes(raw, download.content_type)
    stripped = text.lstrip()
    looks_markup = (
        "html" in content_type
        or "xml" in content_type
        or stripped.startswith("<")
    )
    if looks_markup:
        extracted = html_to_text(text)
        if len(extracted) >= 200:
            return extracted, "text extracted from HTML", encoding
        return None, "HTML page had almost no text", encoding
    return normalize_ws(text), "plain text", encoding


def looks_like_code(text: str) -> bool:
    sample = text[:4000]
    if sample.count("=>") >= 4 and "function" in sample:
        return True
    if sample.count(";") > 40 and sample.count("function") >= 2 and sample.count(". ") < 3:
        return True
    return False


def should_keep(record: dict, download: Download, text: str, form: str) -> tuple[bool, str]:
    match = download.sha256 == record["sha256"]
    host = urlparse(download.final_url or record.get("refetch_url") or "").netloc.lower()
    if match and text and len(text.strip()) >= 40:
        return True, "Fetched bytes match the catalog SHA-256."
    if host in DENY_NETLOCS and not match:
        return False, (
            "Refetch URL did not return the cataloged file "
            f"({host} is a site page, not the text)."
        )
    if form.startswith("DjVu") or form.startswith("zip contains") or form.startswith("pdftotext"):
        return False, form
    if text is None:
        return False, form or "no text extracted"
    stripped = text.strip()
    catalog_size = record.get("size_bytes") or 0
    if len(stripped) < 80:
        return False, "extracted text is too short to be the work"
    if stripped.lstrip().lower().startswith(("<html", "<!doctype", "<head")) or "<script" in stripped[:6000]:
        return False, "fetched page is an HTML application shell, not the text"
    if looks_like_code(stripped):
        return False, "fetched page looks like site code, not the work"
    parsed = urlparse(download.final_url or record.get("refetch_url") or "")
    if (
        not match
        and parsed.netloc.lower().endswith("darwin-online.org.uk")
        and parsed.path in {"", "/"}
    ):
        return False, "refetch URL is the Darwin Online homepage, not the cataloged text"
    if not match and len(stripped) < 400 and catalog_size > 8000:
        return False, (
            "fetched page is much smaller than the cataloged file and the SHA-256 does not match"
        )
    return True, "Fetched bytes do not match the catalog SHA-256. The stored text is the fetched copy."


def assign_names(records: list) -> dict[str, str]:
    used: dict[str, str] = {}
    names: dict[str, str] = {}
    for record in records:
        sha = record["sha256"]
        short = sha[:16]
        if short in used and used[short] != sha:
            short = sha
        used[short] = sha
        names[sha] = short
    return names


def process_record(record: dict, download: Download, names: dict[str, str]) -> dict:
    entry = {
        "sha256": record["sha256"],
        "figure": record["figure"],
        "title": record.get("title"),
        "refetch_url": record.get("refetch_url"),
        "status": download.status,
        "sha256_match": None,
        "fetched_sha256": download.sha256,
        "stored_path": None,
        "bytes": download.nbytes,
        "note": download.note,
        "fetch_date": date.today().isoformat(),
        "explicit_score": 0,
    }
    if not download.ok or download.path is None:
        if download.status == "oversize":
            entry["status"] = "skipped_oversize"
        entry["note"] = download.note or download.status
        return entry
    text, form, encoding = body_from_download(download)
    match = download.sha256 == record["sha256"]
    entry["sha256_match"] = match
    if text:
        entry["explicit_score"] = explicit_score(text)
    if text and is_explicit(text):
        entry["status"] = "withheld_explicit"
        entry["note"] = "Fetched text was withheld because it is sexually explicit."
        return entry
    if record["figure"] == "Marvin Minsky" and text and minsky_disallowed(text):
        entry["status"] = "withheld_policy"
        entry["note"] = "Fetched text was withheld under the Minsky content rule."
        return entry
    keep, reason = should_keep(record, download, text or "", form)
    if not keep or not text:
        entry["status"] = "not_stored"
        entry["note"] = reason
        return entry
    relative = Path("texts") / "public-domain" / slugify(record["figure"]) / f"{names[record['sha256']]}.txt"
    destination = TEXTS.parent.parent / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    header = provenance(record, download.sha256 or "", match, form, reason, encoding)
    body = text if text.endswith("\n") else text + "\n"
    destination.write_text(header + body, encoding="utf-8")
    entry["status"] = "stored"
    entry["stored_path"] = relative.as_posix()
    entry["note"] = reason
    entry["stored_form"] = form
    return entry


def skipped_entry(record: dict, status: str, note: str) -> dict:
    return {
        "sha256": record["sha256"],
        "figure": record["figure"],
        "title": record.get("title"),
        "refetch_url": record.get("refetch_url"),
        "status": status,
        "sha256_match": None,
        "fetched_sha256": None,
        "stored_path": None,
        "bytes": 0,
        "note": note,
        "fetch_date": date.today().isoformat(),
        "explicit_score": 0,
    }


def load_report() -> dict[str, dict]:
    path = DATA / "fetch-report.json"
    if not path.is_file():
        return {}
    data = load_json(path)
    return {item["sha256"]: item for item in data}


def prune_stored() -> None:
    """Drop stored fetches that are site chrome or far smaller than the cataloged file."""
    report_path = DATA / "fetch-report.json"
    if not report_path.is_file():
        raise SystemExit("no fetch report to prune")
    catalog = {record["sha256"]: record for record in load_json(DATA / "catalog.json")}
    report = load_json(report_path)
    dropped = 0
    for item in report:
        if item.get("status") != "stored" or item.get("sha256_match"):
            continue
        rel = item.get("stored_path")
        if not rel:
            continue
        path = TEXTS.parent.parent / rel
        if not path.is_file():
            item["status"] = "not_stored"
            item["note"] = "Stored file was missing."
            item["stored_path"] = None
            dropped += 1
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        header, _, body = text.partition("END PROVENANCE")
        body = body.strip()
        catalog_size = (catalog.get(item["sha256"]) or {}).get("size_bytes") or 0
        reason = None
        if body.lstrip().lower().startswith(("<html", "<!doctype", "<head")) or "<script" in body[:6000]:
            reason = "fetched page is an HTML application shell, not the text"
        elif "Stored form: markup kept because extraction was very short" in header:
            reason = "HTML extraction produced almost no text"
        elif looks_like_code(body):
            reason = "fetched page looks like site code, not the work"
        elif catalog_size > 8000 and len(body) < 400:
            reason = (
                "fetched page is much smaller than the cataloged file and the SHA-256 does not match"
            )
        if reason:
            path.unlink()
            item["status"] = "not_stored"
            item["stored_path"] = None
            item["note"] = reason
            dropped += 1
            print(f"pruned {item.get('figure')}: {item.get('title')}")
    save_json(report_path, report)
    # Remove figure directories that the prune emptied.
    if TEXTS.exists():
        for directory in sorted(TEXTS.rglob("*"), reverse=True):
            if directory.is_dir() and not any(directory.iterdir()):
                directory.rmdir()
    print(f"pruned {dropped}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch public-domain texts for the house encyclopedia.")
    parser.add_argument("--force", action="store_true", help="download again even if a report entry exists")
    parser.add_argument("--prune", action="store_true", help="drop stored fetches that are not the work")
    args = parser.parse_args()
    if args.prune:
        prune_stored()
        return
    catalog = load_json(DATA / "catalog.json")
    public = [record for record in catalog if record.get("rights") == "public-domain"]
    names = assign_names(public)
    previous = {} if args.force else load_report()
    report: dict[str, dict] = {}
    pending = []
    for record in public:
        sha = record["sha256"]
        prior = previous.get(sha)
        if prior and prior.get("status") != "failed":
            if prior.get("status") == "stored":
                stored = prior.get("stored_path")
                if stored and (TEXTS.parent.parent / stored).is_file():
                    report[sha] = prior
                    continue
            else:
                report[sha] = prior
                continue
        url = record.get("refetch_url")
        size = record.get("size_bytes") or 0
        if not url:
            report[sha] = skipped_entry(record, "skipped_no_url", "No refetch URL. Catalog citation only.")
        elif size >= MAX_TEXT_BYTES:
            report[sha] = skipped_entry(
                record,
                "skipped_oversize",
                "Cataloged file is 50 MB or larger and was not fetched.",
            )
        elif not valid_url(url):
            report[sha] = skipped_entry(record, "skipped_bad_url", "Refetch URL is not a usable http(s) URL.")
        else:
            pending.append(record)

    by_url = defaultdict(list)
    for record in pending:
        by_url[record["refetch_url"]].append(record)
    urls = sorted(by_url)
    print(f"public-domain records: {len(public)}", flush=True)
    print(f"skipped without a download: {len(report)}", flush=True)
    print(f"URLs to fetch: {len(urls)}", flush=True)

    report_lock = threading.Lock()

    def persist() -> None:
        with report_lock:
            ordered = []
            for record in public:
                sha = record["sha256"]
                if sha in report:
                    ordered.append(report[sha])
        save_json(DATA / "fetch-report.json", ordered)

    hosts = {urlparse(url).netloc.lower() for url in urls}
    limits = {host: threading.Semaphore(HOST_LIMIT) for host in hosts}

    def fetch_and_store(url: str) -> str:
        try:
            download = fetch_url(url, limits)
        except Exception as exc:
            download = Download(
                ok=False,
                status="failed",
                note=f"{type(exc).__name__}: {exc}",
                final_url=url,
            )
        entries = []
        try:
            for record in by_url[url]:
                try:
                    entries.append((record["sha256"], process_record(record, download, names)))
                except Exception as exc:
                    entries.append(
                        (record["sha256"], skipped_entry(record, "failed", f"{type(exc).__name__}: {exc}"))
                    )
        finally:
            if download.path is not None and download.path.exists():
                download.path.unlink()
        with report_lock:
            for sha, entry in entries:
                report[sha] = entry
        return download.status

    done = 0
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(fetch_and_store, url): url for url in urls}
        for future in as_completed(futures):
            url = futures[future]
            try:
                status = future.result()
            except Exception as exc:
                status = f"worker {type(exc).__name__}"
                print(f"worker failed {url}: {exc}", flush=True)
            done += 1
            if done % 20 == 0 or done == len(urls):
                persist()
                print(f"fetched {done}/{len(urls)} {urlparse(url).netloc} {status}", flush=True)
    persist()
    ordered = [report[record["sha256"]] for record in public]
    save_json(DATA / "fetch-report.json", ordered)
    counts: dict[str, int] = defaultdict(int)
    matches = 0
    stored = 0
    for item in ordered:
        counts[item["status"]] += 1
        if item["status"] == "stored":
            stored += 1
            if item.get("sha256_match"):
                matches += 1
    print(f"stored: {stored} (sha256 match {matches})", flush=True)
    for key in sorted(counts):
        print(f"  {key}: {counts[key]}", flush=True)


if __name__ == "__main__":
    main()
