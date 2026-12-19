// Minimal renderer for the page templates: {{ holes }}, <sc-for>, <sc-if>, on* handlers.
class DCLogic {
  constructor() { this.props = {}; }
  setState(patch) {
    Object.assign(this.state, typeof patch === 'function' ? patch(this.state) : patch);
    if (this.__render) this.__render();
  }
}

(function () {
  const HOLE = /\{\{\s*([^}]+?)\s*\}\}/g;
  const WHOLE = /^\s*\{\{\s*([^}]+?)\s*\}\}\s*$/;

  function lookup(path, scopes) {
    if (path === 'true') return true;
    if (path === 'false') return false;
    if (path === 'null') return null;
    if (/^-?\d+(\.\d+)?$/.test(path)) return Number(path);
    const parts = path.split('.');
    let v;
    for (const s of scopes) { if (s && parts[0] in s) { v = s[parts[0]]; break; } }
    for (let i = 1; i < parts.length && v != null; i++) v = v[parts[i]];
    return v;
  }
  const interp = (str, scopes) => str.replace(HOLE, (_, p) => { const v = lookup(p, scopes); return v == null ? '' : String(v); });

  function renderNodes(nodes, scopes, out) {
    for (const n of nodes) renderNode(n, scopes, out);
  }

  function renderNode(n, scopes, out) {
    if (n.nodeType === 3) { out.appendChild(document.createTextNode(interp(n.nodeValue, scopes))); return; }
    if (n.nodeType !== 1) return;
    const tag = n.localName;
    if (tag === 'sc-for') {
      const list = lookup(n.getAttribute('list').replace(/[{}\s]/g, ''), scopes) || [];
      const as = n.getAttribute('as') || 'item';
      list.forEach((item, i) => renderNodes(n.childNodes, [{ [as]: item, $index: i }].concat(scopes), out));
      return;
    }
    if (tag === 'sc-if') {
      if (lookup(n.getAttribute('value').replace(/[{}\s]/g, ''), scopes)) renderNodes(n.childNodes, scopes, out);
      return;
    }
    const el = document.createElementNS(n.namespaceURI, n.localName);
    let selectValue;
    for (const a of Array.from(n.attributes)) {
      const name = a.name;
      if (name.startsWith('hint-')) continue;
      const whole = a.value.match(WHOLE);
      if (name.startsWith('on')) {
        const fn = whole && lookup(whole[1], scopes);
        if (typeof fn === 'function') el.addEventListener(name.slice(2).toLowerCase(), fn);
        continue;
      }
      if (name === 'data-opts') {
        const opts = lookup(whole[1], scopes) || [];
        for (const o of opts) { const op = document.createElement('option'); op.value = o.v; op.textContent = o.label; el.appendChild(op); }
        continue;
      }
      const val = whole ? lookup(whole[1], scopes) : interp(a.value, scopes);
      if (tag === 'select' && name === 'value') { selectValue = val; continue; }
      if (val === false && /^(disabled|hidden)$/.test(name)) continue;
      el.setAttribute(name, val == null ? '' : String(val));
    }
    renderNodes(n.childNodes, scopes, el);
    if (selectValue !== undefined) el.value = String(selectValue);
    out.appendChild(el);
  }

  function pathOf(node, root) {
    const p = [];
    while (node && node !== root) { const parent = node.parentNode; if (!parent) return null; p.unshift(Array.prototype.indexOf.call(parent.childNodes, node)); node = parent; }
    return node === root ? p : null;
  }
  function nodeAt(path, root) {
    let n = root;
    for (const i of path) { n = n && n.childNodes[i]; }
    return n;
  }

  window.mountPage = function (Component, root, tpl) {
    const c = new Component();
    const frag = tpl.content;
    c.__render = () => {
      const focusPath = pathOf(document.activeElement, root);
      const out = document.createDocumentFragment();
      renderNodes(frag.childNodes, [c.renderVals()], out);
      const x = scrollX, y = scrollY;
      root.replaceChildren(out);
      scrollTo(x, y);
      if (focusPath) { const f = nodeAt(focusPath, root); if (f && f.focus) f.focus({ preventScroll: true }); }
    };
    c.__render();
    return c;
  };
})();
