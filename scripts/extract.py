"""Turn Apple's DocC release notes JSON into flat entries (one per list item)."""
import json, re, sys

RELS = [('27.0', 'notes-27.json', 'https://developer.apple.com/documentation/xcode-release-notes/xcode-27-release-notes'),
        ('27.1', 'notes-27_1.json', 'https://developer.apple.com/documentation/xcode-release-notes/xcode-27_1-release-notes'),
        ('27.2', 'notes-27_2.json', 'https://developer.apple.com/documentation/xcode-release-notes/xcode-27_2-release-notes'),
        ('27.3', 'notes-27_3.json', 'https://developer.apple.com/documentation/xcode-release-notes/xcode-27_3-release-notes')]

def inline(nodes, refs):
    out = []
    for n in nodes or []:
        t = n.get('type')
        if t == 'text':
            out.append(n.get('text', ''))
        elif t == 'codeVoice':
            out.append('`' + n.get('code', '') + '`')
        elif t == 'reference':
            r = refs.get(n.get('identifier'), {})
            out.append(r.get('title') or r.get('url') or '')
        elif t == 'link':
            out.append(n.get('title') or n.get('destination', ''))
        elif t == 'image':
            pass
        else:
            out.append(inline(n.get('inlineContent'), refs))
    return ''.join(out)

def flatten(content, refs, out):
    for n in content or []:
        t = n.get('type')
        if t == 'paragraph':
            out.append(('p', inline(n.get('inlineContent'), refs)))
        elif t in ('unorderedList', 'orderedList'):
            for it in n.get('items', []):
                sub = []
                flatten(it.get('content'), refs, sub)
                out.append(('li', ' '.join(s for _, s in sub)))
        elif t == 'codeListing':
            out.append(('code', '\n'.join(n.get('code', []))))
        elif t == 'aside':
            flatten(n.get('content'), refs, out)

def main(dl, outp):
    items = []
    for rel, fn, url in RELS:
        d = json.load(open(f'{dl}/{fn}', encoding='utf-8'))
        refs = d.get('references', {})
        section = cat = None
        for sec in d.get('primaryContentSections', []):
            for n in sec.get('content', []):
                t = n.get('type')
                if t == 'heading':
                    if n.get('level') == 3:
                        section, cat = n.get('text'), None
                    elif n.get('level') == 4:
                        cat = n.get('text')
                elif t in ('unorderedList', 'orderedList') and cat:
                    for idx, it in enumerate(n.get('items', [])):
                        parts = []
                        flatten(it.get('content'), refs, parts)
                        items.append({'rel': rel, 'url': url, 'area': section, 'cat': cat, 'parts': parts})
    json.dump(items, open(outp, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(len(items))
    from collections import Counter
    print(Counter((i['rel'], i['cat']) for i in items))

main(sys.argv[1], sys.argv[2])
