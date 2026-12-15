.PHONY: build fetch pages

build:
	python3 scripts/build_encyclopedia.py

pages:
	python3 scripts/build_encyclopedia.py --pages-only

fetch:
	python3 scripts/fetch_public_domain.py
