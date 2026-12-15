# About this shelf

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
