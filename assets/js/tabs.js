// Tabs for the docs: the headings between <div class="tabs-begin"> and <div class="tabs-end"> (written by
// tools/build-docs.py from a README's <!-- tabs --> marks) become tabs, each showing what's under its heading.
// Without JavaScript they stay plain sections. A link to a heading opens the tab it's in (and the outer tab, for tabs inside a tab).
document.addEventListener('DOMContentLoaded', function () {
  // First, a code block with its tables (<div class="code-tabs-begin">): one box, switched between Code and each
  // table by the table's heading. Done before the tabs, so a table's heading isn't taken for a tab.
  Array.prototype.slice.call(document.querySelectorAll('.code-tabs-begin')).forEach(function (begin) {
    var nodes = [], end = begin.nextElementSibling;
    while (end && !end.classList.contains('code-tabs-end')) { nodes.push(end); end = end.nextElementSibling; }
    if (!end || !nodes.length) return;
    var box = document.createElement('div'), bar = document.createElement('div'), views = [], view = null;
    box.className = 'code-tabs';
    bar.className = 'code-tabs-bar';
    bar.setAttribute('role', 'tablist');
    box.appendChild(bar);
    function add(name) {
      view = document.createElement('div');
      view.setAttribute('role', 'tabpanel');
      var button = document.createElement('button');
      button.type = 'button';
      button.setAttribute('role', 'tab');
      button.textContent = name;
      bar.appendChild(button);
      box.appendChild(view);
      views.push({ button: button, view: view });
    }
    add('Code');
    var footer = null;
    nodes.forEach(function (el) {
      if (/^H[1-6]$/.test(el.tagName)) { add(el.textContent.trim()); el.remove(); }
      else if (el.classList.contains('code-source') && views.length === 1) { footer = el; }
      else { view.appendChild(el); }
    });
    if (footer) box.appendChild(footer);
    function show(i) {
      views.forEach(function (v, j) { v.view.hidden = j !== i; v.button.setAttribute('aria-selected', String(j === i)); });
    }
    views.forEach(function (v, i) { v.button.addEventListener('click', function () { show(i); }); });
    show(0);
    begin.parentNode.replaceChild(box, begin);
    end.parentNode.removeChild(end);
  });

  // Every other code block gets the same bar, with one tab named for what it holds, so all code looks alike.
  var NAMES = { java: 'Code', clojure: 'Code', js: 'Code', yaml: 'Config', properties: 'Config', xml: 'XML',
    json: 'JSON', sql: 'SQL', bash: 'Shell', html: 'HTML', plaintext: 'Output' };
  Array.prototype.slice.call(document.querySelectorAll('.main-content div.highlighter-rouge')).forEach(function (code) {
    if (code.closest('.code-tabs')) return;
    var lang = (code.className.match(/language-(\w+)/) || [])[1];
    if (!lang || lang === 'mermaid') return;
    var box = document.createElement('div'), bar = document.createElement('div'), button = document.createElement('button');
    box.className = 'code-tabs';
    bar.className = 'code-tabs-bar';
    button.type = 'button';
    button.textContent = NAMES[lang] || lang.toUpperCase();
    button.setAttribute('aria-selected', 'true');
    bar.appendChild(button);
    box.appendChild(bar);
    var footer = code.nextElementSibling;
    code.parentNode.insertBefore(box, code);
    box.appendChild(code);
    if (footer && footer.classList.contains('code-source')) box.appendChild(footer);
  });

  // Innermost first: tabs inside a tab become one box before the outer tabs gather their parts.
  Array.prototype.slice.call(document.querySelectorAll('.tabs-begin')).reverse().forEach(function (begin) {
    var nodes = [], end = begin.nextElementSibling;
    while (end && !end.classList.contains('tabs-end')) { nodes.push(end); end = end.nextElementSibling; }
    if (!end || !nodes.length || !/^H[1-6]$/.test(nodes[0].tagName)) return;
    var level = nodes[0].tagName, box = document.createElement('div'), bar = document.createElement('div');
    box.className = 'tabs';
    bar.className = 'tabs-bar';
    bar.setAttribute('role', 'tablist');
    box.appendChild(bar);
    var tabs = [], panel = null;
    nodes.forEach(function (el) {
      if (el.tagName === level) {
        panel = document.createElement('div');
        panel.className = 'tabs-panel';
        panel.setAttribute('role', 'tabpanel');
        var button = document.createElement('button');
        button.type = 'button';
        button.setAttribute('role', 'tab');
        button.textContent = el.textContent.trim();
        bar.appendChild(button);
        el.classList.add('tabs-heading');
        panel.appendChild(el);
        box.appendChild(panel);
        tabs.push({ id: el.id, button: button, panel: panel });
      } else {
        panel.appendChild(el);
      }
    });
    begin.parentNode.replaceChild(box, begin);
    end.parentNode.removeChild(end);
    function show(i) {
      tabs.forEach(function (t, j) {
        t.panel.hidden = j !== i;
        t.button.setAttribute('aria-selected', String(j === i));
      });
    }
    function fromLink() {
      var target = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
      var i = target ? tabs.findIndex(function (t) { return t.panel.contains(target); }) : -1;
      if (i >= 0) { show(i); box.scrollIntoView(); }
    }
    tabs.forEach(function (t, i) { t.button.addEventListener('click', function () { show(i); }); });
    show(0);
    fromLink();
    window.addEventListener('hashchange', fromLink);
  });
});
