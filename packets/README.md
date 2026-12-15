# Figure packets

A packet adds or reseats one likeness without editing the build scripts. Voltaire is the packet in `packets/voltaire/`. Another card-holder can be added the same way.

## Layout

```
packets/<name>/
  catalog.json              records, same fields as data/catalog.json
  figures.json              one or more figure objects
  missing.json              optional notes for works not yet fetched
  house-writings.tar.gz     optional; members must be house-writings/<slug>/...
```

## Apply

`data/catalog.json`, `data/figures.json`, and `data/missing.json` are the accumulated catalog. From the repository root:

```bash
python3 scripts/merge_packet.py packets/<name>
python3 scripts/fetch_public_domain.py
python3 scripts/build_encyclopedia.py
```

`merge_packet.py` is safe to run again on the same packet.

## How a text moves

If a packet record has the same `sha256` as a record already filed under a different figure, the old record is removed and the packet record replaces it. That is how the three *Traité sur la tolérance* files left Augustine of Hippo's shelf and landed on Voltaire's. A record already filed under the packet's own figure is updated in place.

Figure counts (`source_text_count`, `house_writing_count`, `text_count`, `rights_counts`) are recomputed from the catalog after every merge.

The fetch script only requests records marked `public-domain`. It skips work it has already stored. The build script rewrites the pages from `data/`.
