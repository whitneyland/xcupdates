"""Derive the Swift companion page template from the Xcode page template."""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()

def rep(a, b):
    global s
    if s.count(a) != 1:
        raise SystemExit(f'{s.count(a)} matches: {a[:80]}')
    s = s.replace(a, b)

def cut(pattern, new):
    global s
    found = re.findall(pattern, s, re.S)
    if len(found) != 1:
        raise SystemExit(f'{len(found)} matches: {pattern[:80]}')
    s = re.sub(pattern, lambda _: new, s, count=1, flags=re.S)

MONO = "'JetBrains Mono', ui-monospace, monospace"
rep('<div style="display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 10px">\n<span style="font-weight: 600; font-size: 20px; line-height: 1.2; color: #9AA3B2">changes:&nbsp;</span>\n<h1 style="margin: 0; font-weight: 600; font-size: 20px; line-height: 1.2; color: #C4CE7E">Xcode</h1>\n<span aria-hidden="true" style="font-weight: 600; font-size: 20px; line-height: 1.2; font-weight: 400; color: #3A4150; margin: 0 8px">|</span>\n<a href="Swift.dc.html" style="font-weight: 600; font-size: 20px; line-height: 1.2; color: #7C8696; text-decoration: none">Swift</a>\n</div>', '<div style="display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 10px">\n<span style="font-weight: 600; font-size: 20px; line-height: 1.2; color: #9AA3B2">changes:&nbsp;</span>\n<a href="Main.dc.html" style="font-weight: 600; font-size: 20px; line-height: 1.2; color: #7C8696; text-decoration: none">Xcode</a>\n<span aria-hidden="true" style="font-weight: 600; font-size: 20px; line-height: 1.2; font-weight: 400; color: #3A4150; margin: 0 8px">|</span>\n<h1 style="margin: 0; font-weight: 600; font-size: 20px; line-height: 1.2; color: #C4CE7E">Swift</h1>\n</div>')
rep('aria-label="Xcode version"', 'aria-label="Swift version"')
rep(f'''<span style="font-family: {MONO}; font-size: 12.5px">Build {{{{ buildNo }}}}</span>
<a href="Swift.dc.html#{{{{ swiftVer }}}}" style="font-family: {MONO}; font-size: 12.5px; color: #C4CE7E; text-decoration: none">Swift {{{{ swiftFull }}}}</a>
<span style="font-family: {MONO}; font-size: 12.5px">Clang {{{{ clangNo }}}}</span>''',
f'''<span style="font-family: {MONO}; font-size: 12.5px">{{{{ shipsIn }}}}</span>
<span style="font-family: {MONO}; font-size: 12.5px">{{{{ tagName }}}}</span>''')

# sources: Swift only
cut(r'<section id="sources".*?</section>', '<section id="sources" style="display: flex; flex-direction: column">\n<div style="display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 14px; padding: 10px 0; border-top: 1px solid #262B36"><span style="font-size: 13px; color: #9AA3B2">Swift announcements</span><sc-for list="{{ postLinks }}" as="pl" hint-placeholder-count="5"><a href="{{ pl.h }}" style="font-family: \'JetBrains Mono\', ui-monospace, monospace; font-size: 12.5px">{{ pl.l }}</a></sc-for></div>\n<div style="display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 14px; padding: 10px 0; border-top: 1px solid #262B36"><span style="font-size: 13px; color: #9AA3B2">Swift CHANGELOG</span><a href="https://github.com/swiftlang/swift/blob/main/CHANGELOG.md" style="font-family: \'JetBrains Mono\', ui-monospace, monospace; font-size: 12.5px">swiftlang/swift</a></div>\n<div style="display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 14px; padding: 10px 0; border-top: 1px solid #262B36"><span style="font-size: 13px; color: #9AA3B2">Swift Evolution</span><a href="https://www.swift.org/swift-evolution/" style="font-family: \'JetBrains Mono\', ui-monospace, monospace; font-size: 12.5px">proposals</a></div>\n<div style="display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 14px; padding: 10px 0; border-top: 1px solid #262B36"><span style="font-size: 13px; color: #9AA3B2">Release tags</span><a href="https://github.com/swiftlang/swift/releases" style="font-family: \'JetBrains Mono\', ui-monospace, monospace; font-size: 12.5px">GitHub</a></div>\n</section>')
cut(r'<footer.*?</footer>\n', '''<footer style="border-top: 1px solid #262B36">
<div style="max-width: 1240px; margin: 0 auto; padding: 20px 24px; box-sizing: border-box; font-size: 13px; color: #9AA3B2">Design mockup with real data for Swift 6.3.3 and 6.4.0 through 6.4.4, retrieved Dec 19, 2026.</div>
</footer>
''')

# logic
cut(r"const R = \[.*?\nconst FLAG", """const REL = DATA.releases;
const R = REL.map((x) => x.v);
const DATES = REL.map((x) => x.date);
const KINDS = [
  { k: 'new', name: 'New features', short: 'New', color: '#3A4150', ink: '#E6E8EC' },
  { k: 'breaking', name: 'Source breaks and deprecations', short: 'Breaking', color: '#C7826F', ink: '#D99A88' },
  { k: 'known', name: 'Known issues', short: 'Known issues', color: '#B39A5E', ink: '#CDB57E' },
  { k: 'changed', name: 'Changed behavior', short: 'Changed', color: '#3A4150', ink: '#E6E8EC' },
  { k: 'fixed', name: 'Fixes', short: 'Fixed', color: '#3A4150', ink: '#E6E8EC' }
];
const FLAG""")
last = "REL.length - 1"
rep("state = { from: 3, to: 4,", "state = { from: REL.length - 2, to: REL.length - 1,")
rep("open: { '187122954@27.3': true, 'x642b': true } };", "open: {} };")
rep("const verTabs = [4, 3, 2, 1].map(", "const verTabs = REL.map((x, i) => i).slice(1).reverse().map(")
# each version box links to the first Xcode release that shipped it
rep("Object.assign({ label: R[i], date: DATES[i], on: i === t,", "Object.assign({ label: R[i], date: DATES[i], hasXc: !!REL[i].xcode, noXc: !REL[i].xcode, xv: REL[i].xcode ? REL[i].xcode.split(', ')[0] : '', xcColor: i === t ? '#5C6428' : '#C4CE7E', on: i === t,")
rep('<button type="button" onClick="{{ p.pick }}" aria-pressed="{{ p.on }}" class="vt" style="box-sizing: border-box; min-height: 52px; padding: 6px 12px; display: flex; flex-direction: column; align-items: flex-start; gap: 0; margin-right: -1px; border: 1px solid {{ p.bd }}; background: {{ p.bg }}; color: {{ p.fg }}">\n<span style="font-family: \'JetBrains Mono\', ui-monospace, monospace; font-weight: 500; font-size: 16px">{{ p.label }}</span>\n<span style="font-size: 12px; color: {{ p.sub }}">{{ p.date }}</span>\n</button>',
    '<div class="vt" style="box-sizing: border-box; display: flex; flex-direction: column; margin-right: -1px; border: 1px solid {{ p.bd }}; background: {{ p.bg }}; color: {{ p.fg }}">\n<button type="button" onClick="{{ p.pick }}" aria-pressed="{{ p.on }}" style="flex: 1; box-sizing: border-box; padding: 6px 12px 0; display: flex; flex-direction: column; align-items: flex-start; gap: 0; margin: 0; border: 0; background: none; color: inherit; font: inherit; text-align: left; cursor: pointer">\n<span style="font-family: \'JetBrains Mono\', ui-monospace, monospace; font-weight: 500; font-size: 16px">{{ p.label }}</span>\n<span style="font-size: 12px; color: {{ p.sub }}">{{ p.date }}</span>\n<sc-if value="{{ p.noXc }}" hint-placeholder-val="{{ false }}"><span style="font-size: 12px; padding-bottom: 6px">\u00a0</span></sc-if>\n</button>\n<sc-if value="{{ p.hasXc }}" hint-placeholder-val="{{ false }}"><a href="Main.dc.html#{{ p.xv }}" style="padding: 0 12px 6px; font-size: 12px; white-space: nowrap; color: {{ p.xcColor }}; text-decoration: none">Xcode {{ p.xv }}</a></sc-if>\n</div>')
rep("name: k.name, anchor: 'sec-' + k.k, color: k.color, blurb: k.blurb,", "name: k.name, anchor: 'sec-' + k.k, color: k.color,")
cut(r"\n    const minorCount = .*?\n    const steps = \[\];", "\n    const minorCount = scoped.filter((x) => x.s === 0).length;\n    const steps = [];")
rep("steps.push({ rel: R[i], date: DATES[i], swift: 'Swift ' + SWIFT[i],", "steps.push({ rel: R[i], date: DATES[i], swift: REL[i].xcode ? 'Xcode ' + REL[i].xcode : 'Not in Xcode',")
rep("verSuffix: t - f > 1 ? 'Xcode ' + R[f + 1] + ' to ' + R[t] : 'Xcode ' + R[t],",
    "verSuffix: t - f > 1 ? 'Swift ' + R[f + 1] + ' to ' + R[t] : 'Swift ' + R[t],")
rep("buildNo: TOOL.tBuild.v[t], swiftFull: TOOL.tSwift.v[t], swiftVer: SWIFT[t], clangNo: TOOL.tClang.v[t],",
    "shipsIn: REL[t].xcode ? 'In Xcode ' + REL[t].xcode : 'Not in an Xcode release', tagName: REL[t].tag,\n      postLinks: REL.filter((x) => x.post).map((x) => ({ l: x.v, h: x.post })),")
rep(",\n      corrections: corrections, relisted: relisted, hasRelisted: relisted.length > 0\n", "\n")
rep("'Cumulative across ' + (t - f) + ' releases'", "'Cumulative across ' + (t - f) + ' releases'")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', [w for w in ('TOOL', 'SWIFT[', 'Xcode release notes', 'corrections', 'DATA.excluded') if w in s])
