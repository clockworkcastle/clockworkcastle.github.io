// A temporary review aid: a "Reviewed" tick on each page, kept in this browser only (localStorage), with a ✓ beside
// reviewed pages in the sidebar. Hidden from everyone else: open any page with ?review to switch it on in your
// browser, ?review=off to switch it off. Remove this file and its line in _includes/head_custom.html when done.
document.addEventListener('DOMContentLoaded', function () {
  var KEY = 'docs-review', ON = 'docs-review-on', q = new URLSearchParams(location.search).get('review');
  try {
    if (q === 'off') localStorage.removeItem(ON); else if (q !== null) localStorage.setItem(ON, '1');
    if (!localStorage.getItem(ON)) return;
  } catch (e) { return; }
  var done = {};
  try { done = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) { done = {}; }
  var path = location.pathname.replace(/index\.html$/, '');
  function save() { try { localStorage.setItem(KEY, JSON.stringify(done)); } catch (e) { /* private mode */ } }
  function marks() {
    document.querySelectorAll('.nav-list-link').forEach(function (a) {
      var p = new URL(a.href, location.href).pathname, m = a.querySelector('.review-mark');
      if (done[p] && !m) { m = document.createElement('span'); m.className = 'review-mark'; m.textContent = ' ✓'; a.appendChild(m); }
      if (!done[p] && m) m.remove();
    });
  }
  var h1 = document.querySelector('#main-content h1');
  if (h1) {
    var box = document.createElement('label'), tick = document.createElement('input'), count = document.createElement('span');
    box.className = 'review-box';
    tick.type = 'checkbox';
    tick.checked = !!done[path];
    count.className = 'review-count';
    var show = function () { count.textContent = Object.keys(done).length + ' reviewed'; };
    tick.addEventListener('change', function () {
      if (tick.checked) done[path] = new Date().toISOString().slice(0, 10); else delete done[path];
      save(); marks(); show();
    });
    box.append(tick, ' Reviewed ', count);
    h1.insertAdjacentElement('afterend', box);
    show();
  }
  marks();
});
