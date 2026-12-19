# Scripts

`build.sh` rebuilds `data/*.json` and both pages from the sources below.

- `extract.py DL_DIR data/raw.json` turns Apple's release notes JSON into entries. `DL_DIR` holds the notes downloaded from `https://developer.apple.com/tutorials/data/documentation/xcode-release-notes/xcode-27[_N]-release-notes.json`, named as in `RELS`.
- `extra.py` holds entries Apple's notes omit: Swift toolchain changes and security content.
- `build_data.py` merges them and applies the hand-kept lists: reclassifications (`OV`), exclusions (`EXCLUDE`), and significance (`SIG_FIX`, `MINOR_NEW`).
- `swift_data.py` holds the Swift page's entries, each with its source.
- `Main.template.html` is the Xcode page. `make_swift.py` derives the Swift page from it. `build_site.py` and `runtime.js` turn a template and its data into a standalone page.

A new release needs new download names in `extract.py`, a new version in each template's release lists, and a review of the hand-kept lists.
