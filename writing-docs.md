---
title: Writing Docs
nav_order: 5
permalink: /writing-docs/
---

# Writing Docs

How every Clockwork Castle README and docs page is written, so they all read the same. Each library's `CLAUDE.md`
points here.

## The Order

Three parts, in this order:

1. **Start:** the first page (an overview of what it is and isn't, its features, each linked to its guide section,
   how it works on one call, in general terms, and last the running example that every later page uses), how to
   install it (requirements, then building from source if it isn't published), then how to set it up.
2. **Guide:** one section per feature, named and ordered as the first page's feature list, plus the sections they
   rely on (such as how work is named), placed just before they're needed.
3. **Reference:** one full example with every option (each marked required or its default), then a table of what
   each does; every warning or error with what it usually means and what to do; the limitations; example projects
   (only real ones that use it, never a list of things it might suit).

## A Guide Section

The heading is the feature's name, as in the first page's list: "Allowance Tracking", not "The Now Record".

1. **When you need it:** one or two sentences.
2. **The shortest code that does it,** with what it returns in a comment: `// "5 calls · 902 left"`.
3. **Then the details:** options, edge cases, and links to the reference.

## Layout

Every page and section is laid out the same way, so a reader can scan it:

1. **A lead sentence** – what it's for, or when you need it.
2. **Lists by kind** – named items as "**Name** – what it does"; ordered steps numbered; options as plain bullets.
3. **The code** – the shortest example, results in comments.
4. **Details after** – in short paragraphs of a few lines, or a list. Never a wall of text.
5. **Tables only for reference data** – three or more columns: endpoints, every option, warnings. A two-column
   "name | meaning" table is a dash list instead.

## Code Samples

- Every argument says what it is. Not `estimate(LIVE_MATCH, 60, "every 2 min")` but a named
  `int refreshes = 120 / 2;   // a 2-hour match, one refresh every 2 minutes`.
- What a call returns goes in a comment beside it.
- Numbers agree across sections: pick one moment (952 left, 50 kept spare) and keep to it.

## The Example

- One running example through all the docs, with real values: never "foo", "some" or "a value".
- Say once that it's only an illustration.
- Every code sample uses it, unless the section is about something else (a database, say).

## Writing

- Short sentences and plain words, in British English.
- Names say what something does for the reader, and no two things share a name (a section called "Usage" beside
  "the usage check" confuses).
- Say when a number is an estimate ("about 132 calls"), how it's worked out, and that it's never a promise.
- Headings with a capital for every word ("From Source", "How Calls Are Counted"), except code and file names
  (`application.yaml`); a few words each. Anything longer than a line gets a subheading, not a bold label.
- The same thing done several ways: one heading each, inside `<!-- tabs -->` and `<!-- /tabs -->`, so the site shows
  them as tabs.
- Each fact in one place; link to it from anywhere else.
- Leave other projects' setup to their own docs, and link to them (Spring Boot's Redis setup, say).
- A diagram (Mermaid) where a flow is easier seen than read; it must read well on the site's dark pages.
- Cost lines and numbers first: "12 calls · 538 left".
