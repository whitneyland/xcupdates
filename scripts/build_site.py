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
body = body.replace('href="Main.dc.html"', 'href="./"').replace('href="Swift.dc.html"', 'href="swift.html"')
# footer: no mockup wording on the site
REPO = ' <a href="https://github.com/whitneyland/xcupdates" style="margin-left: 14px; color: #9AA3B2">github.com/whitneyland/xcupdates</a>'
body = re.sub(r'(<footer.*?<div[^>]*>).*?(</div>)', lambda m: m.group(1) + footer + REPO + m.group(2), body, count=1, flags=re.S)

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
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
mountPage(Component, document.getElementById('app'), document.getElementById('tpl'));
</script>
</body>
</html>
'''
Path(out_path).write_text(html, encoding='utf-8')
print(out_path, len(html.encode()), 'bytes', 'select-fix' if n else 'no-select')
