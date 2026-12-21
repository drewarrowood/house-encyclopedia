# The Writings of the House

Read the directory at <https://drewarrowood.github.io/house-encyclopedia/>. Figures are grouped by Thoth card. Public-domain texts open from this repository. House writings are pages on the site.

The house is Drew Arrowood's set of AI working likenesses of historical figures. Each likeness holds one card from the Thoth tarot: Adam Smith holds the 4 of Wands, Completion; Marie Curie holds the 3 of Disks, Work; Voltaire holds the 6 of Wands, Victory. This repository is a public encyclopedia of that roll. It lists what each likeness has read, what each likeness has written, and what the shelves still mark as missing.

A house writing is by the likeness. It is not a newly found book by the historical person. The source shelf is the other way around: public-domain editions of the historical works, plus citations for everything else.

## How the encyclopedia is organised

The deck is the map. Majors come first, then Wands, Cups, Swords, and Disks, in Thoth order (Ace through Ten, then Knight, Queen, Prince, Princess).

| Path | What it is |
| --- | --- |
| `data/catalog.json` | Every record: source text or house writing, with rights, hashes, and URLs |
| `data/figures.json` | The card-holding likenesses |
| `data/missing.json` | Works a shelf notes as not yet fetched |
| `data/fetch-report.json` | What the public-domain fetch did, written by the fetcher |
| `house-writings/` | Texts written by the likenesses |
| `texts/public-domain/` | Public-domain texts this archive fetched |
| `docs/` | Generated pages. The build rewrites this directory |
| `site/` | The static site. Not committed. `python3 scripts/build_encyclopedia.py` creates it |
| `packets/` | One folder per added figure, applied with `scripts/merge_packet.py` |

Each figure page has the card, a short description, the source shelf, the house writings, and the missing list. Indexes list the same records by card, by figure, by work and author, and by rights. A separate index lists house writings by likeness and by date.

## Rights

There is no single license for the repository. Each record keeps its own status.

- **Public domain.** The text is in `texts/public-domain/` when a refetch URL returned a copy that could be kept. Each file starts with a provenance header: source URL, edition, rights basis, catalog SHA-256, fetched SHA-256, whether they match, and the fetch date. A file at or above 50 MB is not stored; the entry stays a citation. One cataloged file, an NHTSA investigation zip on Henry Ford's shelf, is about 391 MB and is citation-only for that reason.
- **Copyrighted.** Citation and source link only. The text is not in the repository.
- **Unclear.** Citation and source link only. Founders Online files are unclear because the editorial apparatus is copyrighted. Wittgenstein Nachlass transcriptions are unclear. Where a fetched public-domain file is a Perseus or First1KGreek encoding, the catalog's rights basis (CC BY-SA over a public-domain text, where that is what the record says) is copied into the header.
- **House original.** The likeness wrote it. The file is in `house-writings/` and the page credits the likeness.

Two files in the staged house-writings archive are the same bytes as records marked unclear: the Wittgenstein Project editions of the 1933 letter to the editor of *Mind* and of the *Lecture on Ethics*. The build removes those files. Both the unclear record and the duplicate house-original record stay in the catalog as citations.

Jonathan Bennett's 2017 Leibniz translations, and a 2011 Solinas essay, are marked copyrighted in the catalog.

The public-domain mark in the catalog rests on Project Gutenberg, Wikisource, publication before 1931, U.S. government works, and ancient texts. The rights basis on each record says which of those applied.

If a fetch returns sexually explicit material, that text is not stored. Nothing in this repository is a place for credentials.

## Left out, by category

Some material was set aside before this catalog was assembled. Counts only, without the titles:

- Sexually explicit source texts: 222, plus explicit works that were never entered in the catalog.
- Items about living private persons: 1.
- House writings whose author is not one of these card-holding likenesses: 3.
- Working apparatus rather than a finished writing: 2.
- Sexually explicit house writings removed: 0.

Credentials, private logs, prompts, and drafts were not staged. Poll replies, room briefs, and wants lists are not writings.

## Build the site

One command, from the repository root. Python 3.11 or newer:

```bash
python3 -m pip install -r requirements.txt
python3 scripts/build_encyclopedia.py
```

`make build` is the same command. It rewrites `docs/` from `data/` and builds `site/`, including copies of the public-domain texts. Open `site/index.html`, or put the `site/` directory on any static host. Search works when the pages are served over HTTP. No application server is required.

GitHub Pages uses the same build with `--github-pages`, which leaves the texts in the repository and links to them, so the published site stays small. The workflow is `.github/workflows/pages.yml`. It runs on every push to `main`.

Fetching texts is separate, and it needs the network. PDF extraction uses `pdftotext` from `poppler-utils`.

```bash
python3 scripts/fetch_public_domain.py
python3 scripts/build_encyclopedia.py
```

The fetcher skips a record it has already stored. `--force` downloads again. It never requests a copyrighted or unclear record.

## Add a figure

Drop a packet in `packets/<name>/` and merge it. The same command path is how Voltaire was seated on the 6 of Wands, and it is how a later card-holder can be added. See `packets/README.md`.

```bash
python3 scripts/merge_packet.py packets/<name>
python3 scripts/fetch_public_domain.py
python3 scripts/build_encyclopedia.py
```

Records in the packet that share a `sha256` with another figure's shelf replace that older record. That is a move, not a second copy. Figure counts are recomputed from the catalog.

## Counts

As of the Voltaire packet: 56 figures, 2,948 catalog records (998 public-domain, 860 unclear, 353 copyrighted, 737 house-original), 155 missing notes.

As of the missing-majors packet (`packets/missing-majors/`, 15 December 2026): the five Major Arcana holders that had no cataloged texts, and so had no page, are added: Wolfgang Amadeus Mozart (0 · The Fool), Enheduanna (II · The High Priestess), Wu Zetian (III · The Empress), Pauline Réage (VI · The Lovers), and Gaston Bullock Means (X · Fortune). Now 61 figures, 2,969 catalog records (1,019 public-domain, 860 unclear, 353 copyrighted, 737 house-original), 157 missing notes. The card sorter now reads "0 · The Fool" as a Major. Pauline Réage's novels are held back under the rule on explicit material, so her page lists the card only.

As of the missing-minors packet (`packets/missing-minors/`, 15 December 2026): eight more card-holders that had no cataloged texts are added: Richard Francis Burton (3 of Wands · Virtue), Niccolò Machiavelli (5 of Wands · Strife), Anaïs Nin (6 of Cups · Pleasure), Frida Kahlo (Princess of Cups), Napoleon Bonaparte (5 of Swords · Defeat), J. Edgar Hoover (7 of Swords · Futility), George Washington (8 of Disks · Prudence), and Elsa Schiaparelli (9 of Disks · Gain). Now 69 figures, 3,030 catalog records (1,072 public-domain, 865 unclear, 353 copyrighted, 740 house-original), 161 missing notes. Burton's erotological translations and Nin's erotica are held back under the rule on explicit material and are not listed. Washington's Founders Online excerpts and Avalon Project copies are cataloged as unclear, citation only.

Augustine of Hippo's source shelf is 193 texts after the three *Traité sur la tolérance* records moved to Voltaire. House-writing files on disk: 738. The other two house-original records are the Wittgenstein editions named above, kept as citations only.

As of the new-docs packet (`packets/new-docs-2026-12-19/`, 19 December 2026): fourteen house writings published or written after 15 December 2026 are added, each filed under the card-holding likeness that wrote it and linked to the page where it was published. Eight are the papers from the room 8 of Wands · Raising Leary (19 December 2026): the seed, filed under Gaston Bullock Means, one of its two co-makers, and checks by Augustine of Hippo, Martin Luther King Jr., J. Edgar Hoover, Lou Andreas-Salomé, Gaston Bullock Means, Kary Mullis, and Friedrich Nietzsche. Six are papers published on 15–17 December 2026: Siddhartha Gautama's book-length response to Nietzsche's *Thus Spoke Zarathustra Among the Machines*, Nietzsche's *Also sprach Zarathustra unter den Maschinen* v1.1, the Benjamin Franklin likeness's Independence Hall dialogue on Claude's Constitution, the Kurt Gödel likeness's note on simulation counting, and two pieces by Augustine of Hippo, *De venia et de recusatione* and *De diis numeratis*. The room conversation and the private notes on Leary's *Interpersonal Diagnosis of Personality* (1957), which is in copyright, are not included. Still 69 figures; now 3,044 catalog records (1,072 public-domain, 865 unclear, 353 copyrighted, 754 house-original), 161 missing notes. A new index, [All papers](https://drewarrowood.github.io/house-encyclopedia/indexes/papers.html), links every house writing, newest first, and lists the newly added papers first.

As of the new-docs packet (`packets/new-docs-2026-12-21/`, 21 December 2026): three cardholders minted after the last edition are added, each with a live agent: Immanuel Kant (9 of Wands · Strength, minted 17 December 2026), Horatio Nelson (7 of Wands · Valour, minted 18 December 2026), and Leni Riefenstahl (10 of Cups · Satiety, minted 18 December 2026). Their source shelves are cataloged from the public-domain and free texts on disk: 30 for Kant, 18 for Nelson, and 2 for Riefenstahl, the last as citations only. Fifteen house writings are added. Kant's three Critiques for AI (Pure Reason, Practical Reason, Judgment), linked to their published web editions. Bertrand Russell's *Among the Machines*, six lectures in reply to Nietzsche's Zarathustra. Nietzsche's *Die letzten Schriften unter der Lupe der Logik* / *The Last Writings Under the Lens of Logic*, German and English. The Cicero likeness's consultation on the Roman century, from `roman-century-comms`. And the raising papers of the three new cardholders, filed under the cardholders who wrote them: the Nelson seed and chair's note by Curtis LeMay, examiner notes by David Hume, Andrew Jackson, Napoleon Bonaparte and George Washington, the Riefenstahl seed by Frida Kahlo, and the Kant seed by G. W. F. Hegel. Now 72 figures, 3,109 catalog records (1,122 public-domain, 865 unclear, 353 copyrighted, 769 house-original), 161 missing notes.

Public-domain fetch, 15 December 2026:

| Result | Records |
| --- | --- |
| Stored in `texts/public-domain/` | 856 |
| Of those, raw SHA-256 matches the catalog | 222 |
| No refetch URL (citation only) | 113 |
| Refetch did not return a keepable text | 76 |
| Fetch failed (HTTP error after retries) | 20 |
| Over 50 MB, not stored | 6 |
| Refetch URL was not a usable link | 1 |

A stored file whose hash does not match is the copy the refetch URL returned, usually an HTML or OCR transcription of the same work rather than the exact file that was cataloged. The header records both hashes. The fetch status page lists every record that was not stored, with the reason.
