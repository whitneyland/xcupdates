import json, sys

def inline(nodes, refs):
    out = []
    for n in nodes or []:
        t = n.get('type')
        if t == 'text':
            out.append(n.get('text', ''))
        elif t == 'codeVoice':
            out.append('`' + n.get('code', '') + '`')
        elif t in ('emphasis', 'strong', 'newTerm', 'inlineHead', 'strikethrough'):
            out.append(inline(n.get('inlineContent'), refs))
        elif t == 'reference':
            r = refs.get(n.get('identifier'), {})
            out.append(r.get('title') or r.get('url') or n.get('identifier', ''))
        elif t == 'link':
            out.append(n.get('title') or n.get('destination', ''))
        elif t == 'image':
            pass
        else:
            out.append(inline(n.get('inlineContent'), refs))
    return ''.join(out)

def block(nodes, refs, depth=0, lines=None):
    if lines is None:
        lines = []
    pad = '  ' * depth
    for n in nodes or []:
        t = n.get('type')
        if t == 'heading':
            lines.append('')
            lines.append('#' * n.get('level', 2) + ' ' + n.get('text', ''))
        elif t == 'paragraph':
            lines.append(pad + inline(n.get('inlineContent'), refs))
        elif t in ('unorderedList', 'orderedList'):
            for it in n.get('items', []):
                sub = block(it.get('content'), refs, depth + 1, [])
                sub = [s for s in sub if s.strip()]
                if sub:
                    lines.append(pad + '- ' + sub[0].strip())
                    lines.extend(sub[1:])
        elif t == 'codeListing':
            for c in n.get('code', []):
                lines.append(pad + '    ' + c)
        elif t == 'aside':
            lines.append(pad + '[' + (n.get('name') or n.get('style', 'note')) + ']')
            block(n.get('content'), refs, depth + 1, lines)
        elif t == 'table':
            for row in n.get('rows', []):
                cells = [' '.join(block(c, refs, 0, [])).strip() for c in row]
                lines.append(pad + ' | '.join(cells))
        else:
            if 'content' in n:
                block(n.get('content'), refs, depth, lines)
            elif 'inlineContent' in n:
                lines.append(pad + inline(n.get('inlineContent'), refs))
    return lines

d = json.load(open(sys.argv[1], encoding='utf-8'))
refs = d.get('references', {})
lines = ['TITLE: ' + d.get('metadata', {}).get('title', '')]
for sec in d.get('primaryContentSections', []):
    block(sec.get('content'), refs, 0, lines)
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print(sys.argv[2], len(lines))
