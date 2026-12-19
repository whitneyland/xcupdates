"""Build a standalone page from a page template, its data and runtime.js.

usage: build_site.py TEMPLATE DATA_JSON OUT_HTML TITLE FOOTER
"""
import json, re, sys
from pathlib import Path

tpl_path, data_path, out_path, title, footer = sys.argv[1:6]
src = Path(tpl_path).read_text(encoding='utf-8')
runtime = (Path(__file__).parent / 'runtime.js').read_text(encoding='utf-8')
data = json.dumps(json.loads(Path(data_path).read_text(encoding='utf-8')), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

xdc = re.search(r'<x-dc>(.*)</x-dc>', src, re.S).group(1)
helmet = re.search(r'<helmet>(.*?)</helmet>', xdc, re.S).group(1).strip()
body = re.sub(r'<helmet>.*?</helmet>', '', xdc, flags=re.S).strip()
logic = re.search(r'<script type="text/x-dc" data-dc-script[^>]*>(.*?)</script>', src, re.S).group(1).replace('/*DATA*/', data)

# the HTML parser drops <sc-for> inside <select>; let the runtime fill options instead
body, n = re.subn(r'(<select [^>]*?)>\s*<sc-for list="\{\{ (\w+) \}\}" as="o"[^>]*>\s*<option value="\{\{ o\.v \}\}">\{\{ o\.label \}\}</option>\s*</sc-for>\s*</select>',
                  r'\1 data-opts="{{ \2 }}"></select>', body)
assert n <= 1
# canvas links become site links
body = body.replace('href="Main.dc.html', 'href="./').replace('href="Swift.dc.html', 'href="swift.html')
# footer: no mockup wording on the site
REPO = ' <a href="https://github.com/whitneyland/xcupdates" style="margin-left: 14px; display: inline-flex; align-items: center; gap: 6px; color: #E6E8EC"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 16 16"><path fill="currentColor" d="M8 0c4.42 0 8 3.58 8 8a8.013 8.013 0 0 1-5.45 7.59c-.4.08-.55-.17-.55-.38 0-.27.01-1.13.01-2.2 0-.75-.25-1.23-.54-1.48 1.78-.2 3.65-.88 3.65-3.95 0-.88-.31-1.59-.82-2.15.08-.2.36-1.02-.08-2.12 0 0-.67-.22-2.2.82-.64-.18-1.32-.27-2-.27-.68 0-1.36.09-2 .27-1.53-1.03-2.2-.82-2.2-.82-.44 1.1-.16 1.92-.08 2.12-.51.56-.82 1.28-.82 2.15 0 3.06 1.86 3.75 3.64 3.95-.23.2-.44.55-.51 1.07-.46.21-1.61.55-2.33-.66-.15-.24-.6-.83-1.23-.82-.67.01-.27.38.01.53.34.19.73.9.82 1.13.16.45.68 1.31 2.69.94 0 .67.01 1.3.01 1.49 0 .21-.15.45-.55.38A7.995 7.995 0 0 1 0 8c0-4.42 3.58-8 8-8Z"/></svg>github.com/whitneyland/xcupdates</a>'
body = re.sub(r'(<footer.*?<div[^>]*>).*?(</div>)', lambda m: m.group(1).replace('font-size: 13px; color: #9AA3B2', 'font-size: 15px; font-weight: 500; color: #E6E8EC') + footer + REPO + m.group(2), body, count=1, flags=re.S)

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<style>
html{{overscroll-behavior-x:none}}
@media (hover:hover) and (pointer:fine){{html{{overflow-y:scroll}}}}
@media (max-width:600px){{#app main,#app footer>div{{padding-left:16px!important;padding-right:16px!important}}}}
</style>
<title>{title}</title>
{helmet}
</head>
<body>
<div id="app"></div>
<template id="tpl">
{body}
</template>
<script>
{runtime}
</script>
<script>
{logic}
const page = mountPage(Component, document.getElementById('app'), document.getElementById('tpl'));
// #<version> in the address selects that release
const fromHash = () => {{ const i = R.indexOf(decodeURIComponent(location.hash.slice(1))); if (i > 0) page.setState({{ to: i, from: i - 1 }}); }};
fromHash();
addEventListener('hashchange', fromHash);
</script>
</body>
</html>
'''
Path(out_path).write_text(html, encoding='utf-8')
print(out_path, len(html.encode()), 'bytes', 'select-fix' if n else 'no-select')
