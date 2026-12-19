"""Builds the site's library pages from the libraries' own READMEs and docs (their repos sit beside this one).

Run from this repo:  python3 tools/build-docs.py
Each README becomes a section in the sidebar: its intro is the section's first page, and each "## " part a page of its
own (Quartermaster's docs/ folder too). Links between parts become links between pages; links to other files in a
repo go to that file on GitHub. Each page ends with links to the one before and after it, in the
sidebar's order. GitHub Pages (Jekyll, the Just the Docs theme) does the rest, search included.
"""
import os
import re
import shutil

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECTS = os.path.dirname(HERE)

# "## " parts too long for one page: each of their "### " parts becomes a page of its own beneath them in the sidebar
SPLIT = {
    'Sommelier': ['Configuration', 'Usage'],
}

# split parts whose pages are listed A to Z in the sidebar (and read in that order), not in the README's order
ALPHABETICAL = {
    'Steward': [],
}

# a split part's page that goes one level further down, beneath the page before it in the README
UNDER = {
}

# a project whose docs are pages of their own in its repo (docs/<section>.md, docs/<section>/<page>.md): the order
# they're read in on the site; anything else in docs/ (decisions, ideas...) stays on GitHub only
DOC_PAGES = {
    'Steward': ['configuration', 'configuration/endpoints', 'configuration/allowances',
                'configuration/allowances/usage-headers', 'configuration/allowances/usage-check',
                'configuration/allowances/rate-limits', 'configuration/allowances/which-responses-cost',
                'configuration/allowances/when-the-api-refuses-a-call', 'configuration/storage',
                'usage', 'usage/spend', 'usage/spend/priorities', 'usage/spend/balance', 'usage/spend/pooled-allowances',
                'usage/spend/when-a-call-is-refused', 'usage/plan', 'usage/plan/plans', 'usage/plan/work',
                'usage/plan/each-calls-values', 'usage/plan/actual-cost', 'usage/fetch', 'usage/fetch/when-its-due',
                'usage/fetch/keeping-the-data', 'usage/fetch/reading', 'usage/fetch/searches', 'usage/web-api',
                'troubleshooting', 'monitoring', 'testing', 'glossary', 'limitations', 'example-projects'],
    'Quartermaster': ['configuration', 'configuration/settings', 'configuration/storage',
                      'usage', 'usage/app-pieces', 'usage/pages-and-the-kit', 'usage/rest-api', 'usage/api-allowances',
                      'troubleshooting', 'testing', 'packaging', 'limitations', 'example-projects'],
}

LIBRARIES = [
    # (folder beside this repo, name, GitHub repo, order in the sidebar)
    ('steward', 'Steward', 'clockworkcastle/steward', 2),
    ('java-local-app-template', 'Quartermaster', 'clockworkcastle/quartermaster', 3),
    ('sommelier', 'Sommelier', 'clockworkcastle/sommelier', 4),
]


def slug(text):
    text = re.sub(r'[`*"\'?!(),.:/]', '', text.lower())
    return re.sub(r'[^a-z0-9]+', '-', text).strip('-')


def front(title, permalink, order, parent=None, has_children=False, own_links=False, grand_parent=None):
    q = lambda v: "'" + v.replace("'", "''") + "'"       # YAML, quotes and all
    lines = ['---', f'title: {q(title)}', f'permalink: {permalink}', f'nav_order: {order}']
    if parent:
        lines.append(f'parent: {q(parent)}')
    if grand_parent:
        lines.append(f'grand_parent: {q(grand_parent)}')
    if has_children:
        lines.append('has_children: true')
        if own_links:                                      # the page's own links already list its pages
            lines.append('has_toc: false')
    return '\n'.join(lines + ['---', '', ''])


def raw(markdown):
    """Liquid would read {{ and {% in code; the page's text is kept as it is."""
    return '{% raw %}\n' + tabs(markdown).strip() + '\n{% endraw %}\n'


def tabs(markdown):
    """A README's <!-- tabs --> ... <!-- /tabs --> parts: on the site, each heading inside is a tab
    (assets/js/tabs.js). On GitHub they stay sections, one after another. Tabs are only for the same thing done
    different ways (application.yaml or a class, Spring Boot or not), never for different things."""
    markdown = re.sub(r'<!-- tabs\b[^>]*-->', '<div class="tabs-begin"></div>', markdown)
    markdown = markdown.replace('<!-- /tabs -->', '<div class="tabs-end"></div>')
    # <!-- code-tabs --> ... <!-- /code-tabs -->: one code block and the tables that explain it (Annotations,
    # Arguments). On the site the block gets a switch (Code, then each table's heading); on GitHub, code then tables.
    markdown = markdown.replace('<!-- code-tabs -->', '<div class="code-tabs-begin"></div>')
    return markdown.replace('<!-- /code-tabs -->', '<div class="code-tabs-end"></div>')


def turn(before, after):
    """Previous and next links at the foot of a page, in the sidebar's order."""
    esc = lambda t: t.replace('&', '&amp;').replace('<', '&lt;')
    left = f'<a href="{before[2]}">&larr; {esc(before[1])}</a>' if before else '<span></span>'
    right = f'<a href="{after[2]}">{esc(after[1])} &rarr;</a>' if after else '<span></span>'
    return ('\n<hr>\n<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">\n'
            f'{left}\n{right}\n</nav>\n')


def build(folder, name, repo, order):
    src = os.path.join(PROJECTS, folder)
    key = name.lower()
    out = os.path.join(HERE, key)
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out)
    readme = open(os.path.join(src, 'README.md'), encoding='utf-8').read()

    # the README's parts: the intro, then each "## " heading
    parts = re.split(r'(?m)^## ', readme)
    intro, sections = parts[0], [p for p in parts[1:]]
    pages = []                                         # (title, slug, text)
    for p in sections:
        title, _, body = p.partition('\n')
        title = title.strip()
        if title.lower() in ('contents',):             # the sidebar replaces it
            continue
        pages.append((title, slug(title), body))
    # Quartermaster's guides
    docs = os.path.join(src, 'docs')
    guides = []
    for page in DOC_PAGES.get(name, []):
        text = open(os.path.join(docs, page + '.md'), encoding='utf-8').read()
        m = re.match(r'#\s+(.+)\n', text)
        title = m.group(1).strip() if m else page.split('/')[-1].replace('-', ' ').title()
        guides.append((title, page, text[m.end():] if m else text))

    # a split part: its intro (before its first "### ") stays its page; each "### " becomes a page beneath it
    children = {}                                      # slug of a split part -> [(title, slug, text)]
    for i, (title, s, body) in enumerate(pages):
        if title in SPLIT.get(name, []):
            bits = re.split(r'(?m)^### ', body)
            children[s] = []
            for b in bits[1:]:
                t, _, text = b.partition('\n')
                children[s].append((t.strip(), slug(t.strip()), re.sub(r'(?m)^#(#{3,5}) ', r'\1 ', text)))
            if title in ALPHABETICAL.get(name, []):
                children[s].sort(key=lambda kid: kid[0].lower())
            pages[i] = (title, s, bits[0])

    under = {slug(t): slug(u) for t, u in UNDER.get(name, {}).items()}
    place = lambda parent, k: f'{parent}/{under[k]}/{k}' if k in under else f'{parent}/{k}'

    anchors = {s: f'/{key}/{s}/' for _, s, _ in pages}
    for parent, kids in children.items():              # a split part's parts: their own pages
        for t, k, text in kids:
            anchors[k] = f'/{key}/{place(parent, k)}/'
            for h in re.findall(r'(?m)^#{3,6} (.+)$', text):
                anchors.setdefault(slug(h), f'/{key}/{place(parent, k)}/#{slug(h)}')
    for _, s, body in pages:                           # a part of a page: that page, at its heading
        for h in re.findall(r'(?m)^#{3,6} (.+)$', body):
            anchors.setdefault(slug(h), f'/{key}/{s}/#{slug(h)}')
    for h in re.findall(r'(?m)^#{3,6} (.+)$', intro):  # the intro's own parts: the section's first page
        anchors.setdefault(slug(h), f'/{key}/#{slug(h)}')
    files = {f'docs/{s}.md': f'/{key}/{s}/' for _, s, _ in guides}
    files.update({'README.md': f'/{key}/'})

    def links(text, here='README.md'):
        def fix(m):
            label, target = m.group(1), m.group(2)
            if re.match(r'[a-z]+:', target) or target.startswith('/'):
                return m.group(0)
            path, _, anchor = target.partition('#')
            if not path:                                       # a part of this page
                return f'[{label}]({anchors.get(anchor, "#" + anchor) if here == "README.md" else "#" + anchor})'
            path = os.path.normpath(os.path.join(os.path.dirname(here), path)).replace(os.sep, '/')
            if path == 'README.md' and anchor in anchors:      # a part of the README: its page on the site
                return f'[{label}]({anchors[anchor]})'
            if path in files:
                return f'[{label}]({files[path]}{"#" + anchor if anchor else ""})'
            return f'[{label}](https://github.com/{repo}/blob/main/{path.lstrip("./")}{"#" + anchor if anchor else ""})'
        text = re.sub(r'(?<!!)\[([^\]]+)\]\(([^)\s]+)\)', fix, text)
        text = text.replace('src="docs/logo.svg"', f'src="/assets/logos/{key}-wordmark.svg"')
        # annotations in tables (`@Pages(...)`): highlighted as Java, as in a code block
        text = re.sub(r'(?m)^\|.*$', lambda row: re.sub(r'`(@[^`|]+)`(?!\{)', r'`\1`{:.language-java .highlight}', row.group(0)), text)
        # a code block's footer (<sub>Example: [..](..)</sub> under it): joined to the block on the site
        text = re.sub(r'(?m)^<sub>(\w+): \[([^\]]+)\]\(([^)\s]+)\)</sub>$',
                      r'<div class="code-source">\1: <a href="\3">\2</a></div>', text)
        return text

    intro = re.sub(r'(?m)^<h1>.*</h1>\s*', '', intro)          # the banner: shown below instead
    intro = re.sub(r'(?ms)^---\s*$.*', '', intro) if '](#' in intro else intro
    head = (f'<img src="/assets/logos/{key}-wordmark.svg" alt="{name}" height="96">\n\n'
            f'[{name} on GitHub](https://github.com/{repo}){{: .btn .btn-primary }}\n\n')
    # every page in the sidebar's order, so each can link to the one before and after it
    reading = [('index.md', name, f'/{key}/',
                front(name, f'/{key}/', order, has_children=True, own_links='**Start:**' in intro) + head + raw(links(intro)))]
    n = 1
    for title, s, body in pages:
        kids = children.get(s, [])
        reading.append((f'{s}.md', title, f'/{key}/{s}/',
                        front(title, f'/{key}/{s}/', n, parent=name, has_children=bool(kids),
                              own_links=bool(kids) and all(f'(#{k[1]})' in body for k in kids))
                        + f'# {title}\n\n' + raw(links(body))))
        if kids:
            os.makedirs(os.path.join(out, s), exist_ok=True)
        titles = {k: t for t, k, _ in kids}
        m = 0
        for t, k, text in kids:
            if k in under:                             # beneath the page before it
                os.makedirs(os.path.join(out, s, under[k]), exist_ok=True)
                head_of = [x for x in kids if under.get(x[1]) == under[k]]
                fm = front(t, f'/{key}/{place(s, k)}/', head_of.index((t, k, text)) + 1,
                           parent=titles[under[k]], grand_parent=title)
            else:
                m += 1
                below = [x for x in kids if under.get(x[1]) == k]
                fm = front(t, f'/{key}/{s}/{k}/', m, parent=title, grand_parent=name, has_children=bool(below),
                           own_links=bool(below) and all(f'(#{x[1]})' in text for x in below))
            reading.append((place(s, k) + '.md', t, f'/{key}/{place(s, k)}/', fm + f'# {t}\n\n' + raw(links(text))))
        n += 1
    titles_of = {s: title for title, s, _ in guides}
    for title, s, body in guides:
        here = f'docs/{s}.md'
        if s.count('/') == 2:                          # docs/<section>/<page>/<part>.md: beneath its page
            page = s.rsplit('/', 1)[0]
            kids = [g for g in guides if g[1].startswith(page + '/')]
            fm = front(title, f'/{key}/{s}/', kids.index((title, s, body)) + 1, parent=titles_of[page],
                       grand_parent=titles_of[page.split('/')[0]])
            os.makedirs(os.path.join(out, page), exist_ok=True)
        elif '/' in s:                                 # docs/<section>/<page>.md: beneath its section
            section = s.split('/')[0]
            kids = [g for g in guides if g[1].startswith(section + '/') and g[1].count('/') == 1]
            parts = [g for g in guides if g[1].startswith(s + '/')]
            fm = front(title, f'/{key}/{s}/', kids.index((title, s, body)) + 1, parent=titles_of[section], grand_parent=name,
                       has_children=bool(parts),
                       own_links=bool(parts) and all(f'({g[1].split("/", 1)[1]}.md)' in body for g in parts))
            os.makedirs(os.path.join(out, section), exist_ok=True)
        else:
            has_kids = any(g[1].startswith(s + '/') for g in guides)
            fm = front(title, f'/{key}/{s}/', n, parent=name, has_children=has_kids,
                       own_links=has_kids and all(f'({g[1]}.md)' in body or f'({g[1].split("/")[1]}.md)' in body
                                                  for g in guides if g[1].startswith(s + '/') and g[1].count('/') == 1))
            n += 1
        reading.append((f'{s}.md', title, f'/{key}/{s}/', fm + f'# {title}\n\n' + raw(links(body, here))))
    for i, (path, _, _, text) in enumerate(reading):
        before = reading[i - 1] if i > 0 else None
        after = reading[i + 1] if i + 1 < len(reading) else None
        open(os.path.join(out, path), 'w', encoding='utf-8').write(text + turn(before, after))
    return len(pages) + len(guides) + sum(len(k) for k in children.values())


if __name__ == '__main__':
    for lib in LIBRARIES:
        print(lib[1], build(*lib), 'pages')
