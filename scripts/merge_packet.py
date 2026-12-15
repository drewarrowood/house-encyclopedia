#!/usr/bin/env python3
"""Merge one figure packet into data/ and house-writings/.

A packet is a directory with:

- catalog.json    records in the same schema as data/catalog.json
- figures.json    one or more figure objects
- missing.json    optional missing-work notes
- house-writings.tar.gz
                  optional archive whose members are house-writings/<slug>/...

If a packet record has the same sha256 as a record already in the catalog, the
old record is removed and the packet record takes its place. That is how a
text moves from one figure to another. Running the same packet again updates
those records in place.

Usage:
    python3 scripts/merge_packet.py packets/voltaire
"""

from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from house_common import (  # noqa: E402
    DATA,
    ROOT,
    load_json,
    recompute_figure_counts,
    safe_extract_house_tar,
    save_json,
)


def apply_catalog(catalog: list, incoming: list) -> list:
    """Move or update records by sha256.

    The base catalog can list the same bytes twice (two records, one sha256).
    A packet record replaces every existing record with that sha256 filed under
    a different figure, and updates one record already filed under its own
    figure. Same-figure records of another kind are left in place.
    """
    packet_seen = set()
    for record in incoming:
        sha = record["sha256"]
        if sha in packet_seen:
            raise SystemExit(f"duplicate sha256 inside the packet: {sha}")
        packet_seen.add(sha)
        matches = [
            index
            for index, current in enumerate(catalog)
            if current is not None and current["sha256"] == sha
        ]
        others = [index for index in matches if catalog[index]["figure"] != record["figure"]]
        same = [index for index in matches if catalog[index]["figure"] == record["figure"]]
        same_kind = [index for index in same if catalog[index].get("kind") == record.get("kind")]
        for index in others:
            catalog[index] = None
        if same_kind:
            catalog[same_kind[0]] = record
        elif same and not others:
            catalog[same[0]] = record
        else:
            catalog.append(record)
    return [record for record in catalog if record is not None]


def apply_figures(figures: list, incoming: list) -> list:
    by_name = {figure["name"]: figure for figure in figures}
    for figure in incoming:
        name = figure["name"]
        if name in by_name:
            by_name[name].update(figure)
        else:
            figures.append(figure)
            by_name[name] = figure
    return figures


def apply_missing(missing: list, incoming: list) -> list:
    positions = {
        (item["figure"], item["work"]): index for index, item in enumerate(missing)
    }
    for item in incoming:
        key = (item["figure"], item["work"])
        if key in positions:
            missing[positions[key]] = item
        else:
            positions[key] = len(missing)
            missing.append(item)
    return missing


def merge_packet(packet_dir: Path) -> None:
    catalog_path = packet_dir / "catalog.json"
    figures_path = packet_dir / "figures.json"
    if not catalog_path.is_file() or not figures_path.is_file():
        raise SystemExit(
            f"{packet_dir} needs catalog.json and figures.json"
        )
    catalog = apply_catalog(load_json(DATA / "catalog.json"), load_json(catalog_path))
    figures = apply_figures(load_json(DATA / "figures.json"), load_json(figures_path))
    missing_path = packet_dir / "missing.json"
    missing = load_json(DATA / "missing.json")
    if missing_path.is_file():
        missing = apply_missing(missing, load_json(missing_path))
    recompute_figure_counts(figures, catalog)
    save_json(DATA / "catalog.json", catalog)
    save_json(DATA / "figures.json", figures)
    save_json(DATA / "missing.json", missing)

    tar_path = packet_dir / "house-writings.tar.gz"
    extracted = 0
    if tar_path.is_file():
        extracted = safe_extract_house_tar(tar_path, ROOT)

    counts = Counter(record["rights"] for record in catalog)
    print(f"packet: {packet_dir.name}")
    print(f"figures: {len(figures)}")
    print(f"records: {len(catalog)}")
    for key in ("public-domain", "copyrighted", "unclear", "house-original"):
        print(f"  {key}: {counts[key]}")
    print(f"missing: {len(missing)}")
    print(f"house-writing files extracted from packet: {extracted}")


def main(argv: list[str]) -> None:
    if len(argv) != 2:
        raise SystemExit("usage: python3 scripts/merge_packet.py packets/<name>")
    packet_dir = Path(argv[1])
    if not packet_dir.is_absolute():
        packet_dir = ROOT / packet_dir
    if not packet_dir.is_dir():
        raise SystemExit(f"packet directory not found: {packet_dir}")
    for name in ("catalog.json", "figures.json", "missing.json"):
        if not (DATA / name).is_file():
            raise SystemExit(
                f"data/{name} is missing. Place the base catalog in data/ before merging."
            )
    merge_packet(packet_dir)


if __name__ == "__main__":
    main(sys.argv)
