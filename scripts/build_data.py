"""Build the mockup's ITEMS array from Apple's notes plus curated overrides and extra sources."""
import json, re, sys

raw = json.load(open(sys.argv[1], encoding='utf-8'))
extra = json.load(open(sys.argv[2], encoding='utf-8'))  # toolchain + security entries
out = sys.argv[3]

REL_INDEX = {'26.6': 0, '27.0': 1, '27.1': 2, '27.2': 3, '27.3': 4}
CAT = {'New Features': 'new', 'Resolved Issues': 'fixed', 'Known Issues': 'known', 'Deprecations': 'breaking'}

RECLASS = 'reclass'
OV = {
    # Breaking or behavior changes Apple filed under New Features
    '161837535': dict(k='breaking', f=RECLASS, ft='Filed under New Features. It changes the default architectures.',
                      t='`ARCHS_STANDARD` drops x86_64 when the macOS or DriverKit deployment target is 27.0 or later',
                      i='Targets that move to a macOS 27 deployment target build Apple silicon only unless `ARCHS` adds x86_64.'),
    '136303612': dict(k='breaking', f=RECLASS, ft='Filed under New Features. It can turn a build that worked into a scan error.',
                      t='Swift dependency scanning now requires unique Clang module names across all visible module maps',
                      i='Vendored sources that ship a module.modulemap redeclaring an SDK module, or the same module name on two header search paths, now fail the scan.'),
    '114401122': dict(k='changed', f=RECLASS, ft='Filed under New Features. It also changes the default for every UIKit IB document.',
                      t='Interface Builder compiles UIKit documents with the new `toolchain` mode by default, without a simulator',
                      i='Build servers no longer need a simulator runtime to compile storyboards and xibs. Opt out with `IBC_COCOATOUCH_COMPILER_MODE = simulator`.'),
    '183763393': dict(k='changed', s=0),
    '60970746': dict(k='changed'),
    # Filed under Known Issues but a source break
    '180969028': dict(k='breaking', f=RECLASS, ft='Filed under Known Issues. Apple calls it a known source break from SE-0508.',
                      t='Computed properties with an `init` accessor and a collection literal default no longer compile when the getter comes first'),
    # Filed under Resolved Issues but a removal, new feature or behavior change
    '179880477': dict(k='breaking', f=RECLASS, ft='Filed under Resolved Issues. It removes a flag.',
                      t='`devicectl device info details --show` removed; full properties are always printed',
                      i='Scripts that pass `--show` fail. Read the `properties` dictionary from the JSON output instead.'),
    '178920247': dict(k='new', f=RECLASS, ft='Filed under Resolved Issues. It adds a preference.',
                      t='New `hostKeybindingPolicy` preference decides whether key combos go to Device Hub or the device'),
    '164183224': dict(k='changed', f=RECLASS, ft='Filed under Resolved Issues. It is a default change.',
                      t='Queue Debugging backtrace recording is now off by default'),
    '177394870': dict(k='changed', f=RECLASS, ft='Filed under Resolved Issues. It changes isolation of #Preview bodies.',
                      t='Code inside `#Preview` now runs explicitly on the main actor'),
    '105131888': dict(k='changed', f=RECLASS, ft='Filed under Resolved Issues. It is a behavior change.',
                      t='Simulators booted for previews now shut down when idle, within a budget based on the Mac'),
    '130508488': dict(k='changed', f=RECLASS, ft='Filed under Resolved Issues. It changes what Test Repetition Mode repeats.',
                      t='Test Repetition Mode repeats individual Swift Testing test cases instead of the whole test plan'),
    '161588649': dict(k='changed', t='`+[NSURL URLWithString:]` no longer double-encodes `%` in valid percent-escapes',
                      i='Code that compensated for the double encoding may now produce different URLs.'),
    '187484157': dict(k='new', f=RECLASS, ft='Filed under Resolved Issues. It adds support that did not exist.',
                      t='Device Hub supports input to iOS 17 simulator devices'),
    '186442676': dict(k='new', f=RECLASS, ft='Filed under Resolved Issues. It adds tool capability.',
                      t='RenderPreview MCP tool returns available render destinations and accepts a destination'),
    '169537162@27.3': dict(k='new', f=RECLASS, ft='Filed under Resolved Issues. It adds a gesture that was unsupported in 27.0.',
                           t='Device Hub simulates two-finger touch gestures with option-drag on iPhone and iPad'),
    '191843675': dict(k='new', f=RECLASS, ft='Filed under Resolved Issues. It adds tool capability.',
                      t='RenderPreview MCP tool can select child and multi-select preview variants'),
    '192494743': dict(k='changed', f=RECLASS, ft='Filed under Resolved Issues. It changes output file names.',
                      t='RenderPreview MCP tool writes files with simple, URL-style names'),
    '187122954': dict(k='breaking', f=RECLASS, ft='Filed under Resolved Issues. It can hide every simulator on an affected Mac.',
                      t='Simulators are not discovered if /Library/Developer/CoreSimulator permissions were relaxed',
                      i='Runner images or setup scripts that loosened permissions on /Library, /Library/Developer or /Library/Developer/CoreSimulator must restore root:wheel 755.'),
    # Deprecations and removals with CI impact
    '165165518': dict(t='ld64 removed; `-ld_classic` no longer supported',
                      i='Projects and package flags that pass `-ld_classic` fail to link. Remove the flag from `OTHER_LDFLAGS` and xcconfig files.'),
    '162138432': dict(t='Xcode 27 installs and runs only on Apple silicon Macs',
                      i='Intel Mac CI runners cannot use Xcode 27. Universal apps still back deploy to macOS 12.'),
    '166097304': dict(t='Instruments requires iOS 17, watchOS 10 or tvOS 17 devices'),
    '160482487': dict(t='Device Hub keyboard and pointer input requires macOS 15, iOS 18, tvOS 18, watchOS 11 or visionOS 2 and later'),
    '188227249': dict(t='View Body and View Properties instruments removed; use the SwiftUI instrument'),
    '170066290': dict(t='On Demand Resources and `NSBundleResourceRequest` deprecated in favor of Background Assets'),
    '144168701': dict(t='`PreviewProvider` and its preview modifiers deprecated'),
    '183772705': dict(t='devicectl JSON v5 deprecates `hardwareProperties`, `deviceProperties` and `connectionProperties`'),
    '178191050': dict(t='libc++ raises its macOS minimum to 11.0 and changes `multimap::find`, `map::lower_bound` and several ABI defaults',
                      i='Code that relied on `find` returning the first equal element, or on non strict-weak-order comparators, changes behavior. Escape hatch: `_LIBCPP_ENABLE_LEGACY_TREE_LOWER_UPPER_BOUND`.'),
    '178191000': dict(t='libc++ adds 14 C++26 papers including `std::optional<T&>`, `views::zip` and `views::indices`, with faster containers and algorithms'),
    '111337953': dict(t='Xcode ships as an Apple Encrypted Archive (`.aea`); 27.3 is the last `.xip` release',
                      i='Install scripts that extract `.xip` need a path for `.aea` (`archiveutil extractXcodeAEA`) before the next release.'),
    '172404678': dict(t='Icon Composer 2.0 adds a sharper rendering mode with refractivity, outside specular and deeper shadows'),
    '48372360': dict(t='Mac mouse and trackpad gestures work with UIKit controls on iOS devices and simulators in Device Hub'),
    '188634387': dict(t='Device Hub sends iPad touches from Sidecar or a touch MacBook to the device as real touches'),
    '189236369': dict(t='Device Hub adds shake, fall and memory pressure simulation, slow animations, bezel hiding and new app settings'),
    '181836944': dict(t='Preview of an MCP server that runs without an open workspace: `sudo xcrun mcp-server enable`'),
    '178470032': dict(t='Agent plug-ins can set custom icons and tool titles for their MCP servers through `_meta` fields'),
    '178019157': dict(t='`wifiAware` extensions on `NWParameters` are available for configuring Wi-Fi Aware'),
}

# Excluded entries with reasons
EXCLUDE = {
    '179068335': 'beta', '182718545': 'beta', '177417812': 'beta', '190126101': 'beta',
    '183459025': 'dup',
}

SIG_FIX = {'180420035', '183624872', '191979844', '190012895', '187057599', '176141854', '183772989',
           '180632487', '182214955', '186354589', '187747632', '191245654', '174776249', '177021285'}
MINOR_NEW = {'50558735', '69098114', '112283690', '120794625', '130279660', '130528710', '168232126', '172516226',
             '177008275', '179565486', '169208779', '168608491', '168608830', '174178766', '177747192', '183547490',
             '176385678', '181078347', '177076406', '182215198', '166028723', '184136239', '188404842', '188637563',
             '176531615', '190440819', '58151217', '73868296', '167697855', '163315840', '170272998', '173043672'}

ID_RE = re.compile(r'\s*\((\d{7,9})\)')
FB_RE = re.compile(r'\s*\((FB\d+)\)')

def clean(s):
    s = ID_RE.sub('', s)
    s = FB_RE.sub('', s)
    return s.strip()

def first_sentence(s):
    m = re.search(r'(?<!e\.g)(?<!i\.e)(?<!etc)\.\s+(?=[A-Z`“"(])', s)
    if m:
        return s[:m.start() + 1], s[m.end():]
    return s, ''

def segs(s):
    out = []
    for i, part in enumerate(re.split(r'`', s)):
        if part:
            out.append({'t': part, 'm': i % 2})
    return out

items = []
seen_known = {}
excluded = []
for e in raw:
    full = ' '.join(p[1] for p in e['parts'])
    radars = ID_RE.findall(full)
    fbs = FB_RE.findall(full)
    rid = radars[0] if radars else ''
    if rid in EXCLUDE:
        excluded.append({'r': REL_INDEX[e['rel']], 'why': EXCLUDE[rid], 'text': clean(first_sentence(clean(e['parts'][0][1]))[0]).replace('`', ''), 'id': rid})
        continue
    paras, codes, work, listbits = [], [], '', []
    for kind, txt in e['parts']:
        if kind == 'p':
            if txt.startswith('Workaround:'):
                work = clean(txt[len('Workaround:'):])
            else:
                paras.append(clean(txt))
        elif kind == 'li':
            listbits.append(clean(txt))
        elif kind == 'code':
            codes.append(txt)
    lead = paras[0] if paras else (listbits[0] if listbits else '')
    lead = re.sub(r'^Fixed:\s*', '', lead)
    lead = re.sub(r'^Fixed\s+', 'Fixed ', lead)
    title, rest = first_sentence(lead)
    title = title.rstrip(':').rstrip()
    if title.endswith('.') and not title.endswith('etc.'):
        title = title[:-1]
    detail_bits = [rest] if rest else []
    detail_bits += paras[1:]
    if listbits and paras:
        detail_bits.append('; '.join(b.rstrip('.') for b in listbits) + '.')
    detail = ' '.join(b for b in detail_bits if b).strip()
    key = rid + '@' + e['rel']
    ov = dict(OV.get(key) or OV.get(rid) or {})
    k = ov.get('k', CAT[e['cat']])
    if ov.get('t'):
        # keep Apple's full wording in the detail when the headline is rewritten
        bits = [lead] + paras[1:]
        if listbits and paras:
            bits.append('; '.join(b.rstrip('.') for b in listbits) + '.')
        detail = ' '.join(b for b in bits if b).strip()
        title = ov['t']
    if 's' in ov:
        sig = ov['s']
    elif k == 'fixed':
        sig = 1 if rid in SIG_FIX else 0
    elif k == 'new':
        sig = 0 if rid in MINOR_NEW else 1
    else:
        sig = 1
    item = {
        'id': key, 'r': REL_INDEX[e['rel']], 'k': k, 'a': e['area'], 's': sig,
        'ts': segs(title), 'ds': segs(detail) if detail else [], 'code': codes[0].strip() if codes else '',
        'ws': segs(work) if work else [], 'is': segs(ov['i']) if ov.get('i') else [],
        'f': ov.get('f', ''), 'ft': ov.get('ft', ''),
        'radar': radars, 'src': [{'l': 'Xcode ' + e['rel'] + ' notes · ' + ' · '.join(radars + fbs), 'h': e['url']}],
        'q': (title + ' ' + detail + ' ' + work + ' ' + ' '.join(radars + fbs) + ' ' + e['area']).lower().replace('`', ''),
    }
    items.append(item)

# Known issues: collapse repeats, link to fixes by issue number
by_radar = {}
for it in items:
    for rd in it['radar'][:1]:
        by_radar.setdefault(rd, []).append(it)
final = []
for it in items:
    rd = it['radar'][0] if it['radar'] else None
    group = by_radar.get(rd, [it])
    if it['k'] == 'known':
        knowns = [g for g in group if g['k'] == 'known']
        if knowns[0] is not it:
            excluded.append({'r': it['r'], 'why': 'repeat', 'id': rd,
                             'text': ''.join(s['t'] for s in it['ts']) + ' (first listed in ' + ['26.6', '27.0', '27.1', '27.2', '27.3'][knowns[0]['r']] + ')'})
            continue
        fixes = [g for g in group if g['k'] != 'known' and g['r'] > it['r']]
        it['res'] = fixes[0]['r'] if fixes else None
    else:
        knowns = [g for g in group if g['k'] == 'known' and g['r'] < it['r']]
        it['intro'] = knowns[0]['r'] if knowns else None
    final.append(it)

for x in extra:
    x.setdefault('q', (''.join(s['t'] for s in x['ts']) + ' ' + ''.join(s['t'] for s in x.get('ds', [])) + ' ' + x['a']).lower())
    final.append(x)

for it in final:
    it.pop('radar', None)
    it.setdefault('res', None)
    it.setdefault('intro', None)

json.dump({'items': final, 'excluded': excluded}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
from collections import Counter
print(len(final), 'items', len(excluded), 'excluded', Counter(x['why'] for x in excluded))
print(Counter((i['r'], i['k']) for i in final))
print('reclass', sum(1 for i in final if i['f'] == 'reclass'))
