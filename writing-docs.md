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
2. **Guide:** one section per feature, named as in the first page's feature list, plus the sections they rely on
   (such as how work is named). On the site, a guide's pages are listed A to Z.
3. **Reference:** every warning or error with what it usually means and what to do; the limitations; example
   projects (only real ones that use it, never a list of things it might suit).

## Set Up

- **Only the steps a reader actually does,** numbered, each a page with a short title (Allowances, Clients, Refused
  Calls). Set Up's intro says once that they come after installing; no page repeats it.
- **No step that is "nothing to do".** What a framework does for you is one line in Set Up's intro.
- **Every way of doing a step on that step's page,** as tabs (in `application.yaml`, as a Spring bean, as a plain
  Java class), not as extra pages ("Without Spring", "Other Clients").
- **A step's options on that step's page:** one table, the `application.yaml` name and the class method side by side,
  with each default. No separate Configuration page. A setting that isn't a step's (where the count is kept) goes on
  the page about that thing (Storage).
- **Every page with settings ends with a table,** in the same columns: in `application.yaml`, in a class (or in
  code, or without Spring), what it sets, required (yes or no), its default (– when required). The
  code columns hold only code; an example value goes in what it sets ("such as `10/minute`"). Its heading says what the rows are: **Options** (settings you
  may change), **Arguments** (what you pass in code, required or not) or **Annotations** (an annotation's
  attributes). Options and Annotations go A to Z by their first column; Arguments go in the order they're passed, numbered
  (where several calls take them in different orders, a table of each call's order, then one of what each is). A column with nothing in it is left out
  (Arguments have no `application.yaml` column). No table that would only repeat the code just above it. A setting can appear on more than one page (Allowances lists them all; Priorities
  lists its two).
- **A part of a step that needs its own page** goes beneath it (Usage Headers beneath Allowances), and the step links
  to it where the reader first meets it.

## A Guide Section

The heading is the feature's name, as in the first page's list: "Allowance Status", not "The Now Record".
A guide section shows the code your app runs; its settings are set up once, so it links to their options rather than
showing them again (no `application.yaml` tabs in the guide).

1. **When you need it:** one or two sentences.
2. **The shortest code that does it,** with what it returns in a comment: `// "5 calls · 902 left"`.
3. **Then the details:** options, edge cases, and links to the reference.

## Layout

Every page and section is laid out the same way, so a reader can scan it:

1. **A lead sentence** – what it's for, or when you need it. A page's intro is three sentences at most.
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
- Never a real app's names, APIs or numbers (a reader can't know them): those go only in Example Projects.
- Prose says what a feature is for in general terms ("what a person is waiting for", "a run"); the example's own
  words (matches, fixtures) stay in its code, comments and numbers.

## Writing

- Short sentences and plain words, in British English. Developers' own words where they're clearer: a "response"
  and its "response body", not an "answer".
- Names say what something does for the reader, and no two things share a name (a section called "Usage" beside
  "the usage check" confuses).
- Say when a number is an estimate ("about 132 calls"), how it's worked out, and that it's never a promise.
- Headings with a capital for every word ("From Source", "How Calls Are Counted"), except code and file names
  (`application.yaml`); one to three words where they can be. Anything longer than a line gets a subheading, not a bold label.
- The same thing done several ways: one heading each, inside `<!-- tabs -->` and `<!-- /tabs -->`, so the site shows
  them as tabs. Each tab is complete on its own (never "the rest as above"); what applies to all of them goes before
  or after the tabs. No line introducing the tabs ("pick a tab"): they speak for themselves.
- No "next, see…" lines at the end of a page: the site's Previous and Next links do that.
- No version history ("0.1 called this…", "until 1.0"): the docs say how it works now; what changed, and when, is
  in the changelog.
- Each fact in one place; link to it from anywhere else. The link goes on the words that name it ("the [priority](#) it runs
  at"), not in brackets after them ("the priority it runs at ([Priorities](#))").
- Leave other projects' setup to their own docs, and link to them (Spring Boot's Redis setup, say).
- A diagram (Mermaid) where a flow is easier seen than read; it must read well on the site's dark pages.
- Cost lines and numbers first: "12 calls · 538 left".
