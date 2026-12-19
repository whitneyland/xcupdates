Source for https://xcupdates.whitneyland.com. scripts/README.md says what each script does; scripts/build.sh rebuilds; push to main deploys.

## Updating for a new release

Detect: Apple's releases feed https://developer.apple.com/news/releases/rss/releases.rss (ignore beta and RC titles) and Swift's forum announcements https://forums.swift.org/c/announcements/9.rss.

Sources and their traps:
- Xcode notes: fetch the DocC JSON, not the HTML page: https://developer.apple.com/tutorials/data/documentation/xcode-release-notes/xcode-<major>[_<minor>]-release-notes.json
- Apple's notes say only "Swift 6.4". Exact Swift, Clang, build and SDK versions come from https://xcodereleases.com/data.json.
- Xcode skips Swift patch releases that are non-Darwin only (6.4.1, 6.4.3). Their fixes reach Xcode in the next one it ships; credit them there.
- Security fixes are not in the notes. They are on Apple's security pages (index: https://support.apple.com/en-us/100100), sometimes none for a release, and CVEs are added weeks later. Recheck for two weeks.
- Apple's notes misfile entries (new features under Resolved Issues), repeat entries across releases, and include beta-only fixes. Handle with OV, EXCLUDE, SIG_FIX and MINOR_NEW in build_data.py. Known issues and their later fixes are linked by Apple's issue number.
- Swift patch releases: the forum announcement is the source, but read the replies. The release manager sometimes says a listed fix didn't ship, and regressions show up there.
- Swift x.y.0: use the CHANGELOG, Swift Evolution proposals marked implemented, and SwiftPM release notes. The swift.org blog sometimes claims features from an earlier version; the CHANGELOG and proposal win.

Update: new versions in R, DATES, SWIFT and TOOL in scripts/Main.template.html, download names in RELS in extract.py, entries in extra.py and swift_data.py, footer dates in build.sh.

Finish: list anything you couldn't source or where sources disagreed.
