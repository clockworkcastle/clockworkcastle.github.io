// Tabs for the docs: the headings between <div class="tabs-begin"> and <div class="tabs-end"> (written by
// tools/build-docs.py from a README's <!-- tabs --> marks) become tabs, each showing what's under its heading.
// Without JavaScript they stay plain sections. A link to a heading opens the tab it's in (and the outer tab, for tabs inside a tab).
document.addEventListener('DOMContentLoaded', function () {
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
