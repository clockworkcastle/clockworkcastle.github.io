# clockworkcastle.github.io

The documentation site of [Clockwork Castle](https://github.com/clockworkcastle), served by GitHub Pages at
<https://clockworkcastle.github.io>. It uses the [Just the Docs](https://just-the-docs.com) theme, which GitHub builds
itself: search and the sidebar come with it.

## Updating The Docs

The library pages (`steward/`, `quartermaster/`, `sommelier/`) are made from each library's README and docs. With the
library repos beside this one:

```
python3 tools/build-docs.py
```

Then commit and push. Edit the libraries' own docs, not these pages.

A README's long parts can be split: list them in `SPLIT` in `tools/build-docs.py` (Steward's Set Up, Modes, Usage, How Calls Are Counted, Storage and Reference), and
each of their `### ` parts becomes a page of its own beneath them in the sidebar. The README stays one file on GitHub. One of those pages can
go a level further down, beneath the page before it: list it in `UNDER` (Steward's Usage Headers, beneath Allowances). A split part's pages can be listed A to Z
instead of in the README's order: list it in `ALPHABETICAL` (Steward's Usage).

The same thing done several ways (Steward's allowance in YAML, as a Spring bean, as a plain class) can be tabs:
put `<!-- tabs -->` and `<!-- /tabs -->` around its headings in the README. On the site each heading is a tab
(`assets/js/tabs.js`); on GitHub they stay sections.

Every library page ends with Previous and Next links, in the sidebar's order, so a section reads like a book from top
to bottom. `build-docs.py` adds them; the READMEs don't need them.

## Decisions

- **Just the Docs, extended through its own hooks** (6 Dec 2026). Styles in `_sass/custom/custom.scss`, scripts through
  `_includes/head_custom.html`, everything else in `build-docs.py`; the theme's own files are never edited, so
  upgrading it stays a one-line change. No theme of our own: search, the sidebar, dark mode and mobile come free.
  If the extras keep growing (tabs and Previous/Next so far; versioned docs or callouts next), the way out is an
  existing docs tool that has them, such as MkDocs Material, built by a GitHub Action from the same pages.

## What's Where

| Path | What it is |
|---|---|
| `_config.yml` | the site's settings (theme, search, links) |
| `index.md` | the home page |
| `_sass/color_schemes/castle.scss` | navy and copper colours |
| `assets/clockworkcastle.svg`, `.png` | the castle: the org's own logo |
| `assets/logos/<name>.svg`, `.png` | each library's square icon |
| `assets/logos/<name>-wordmark.svg`, `.png` | each library's icon with its name |
