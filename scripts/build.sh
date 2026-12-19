#!/bin/zsh
# Rebuild data and both pages. Run from anywhere.
set -euo pipefail
cd "${0:A:h}/.."
python3 -I scripts/extra.py data/extra.json
python3 -I scripts/build_data.py data/raw.json data/extra.json data/data.json
python3 -I scripts/swift_data.py
mkdir -p build
python3 -I scripts/make_swift.py scripts/Main.template.html build/Swift.template.html
python3 -I scripts/build_site.py scripts/Main.template.html data/data.json index.html "Xcode changes" "Data retrieved Dec 18, 2026."
python3 -I scripts/build_site.py build/Swift.template.html data/swift.json swift.html "Swift changes" "Data retrieved Dec 19, 2026."
