---
title: Writing docs
nav_order: 5
permalink: /writing-docs/
---

# Writing docs

How every Clockwork Castle README and docs page is written, so they all read the same. Each library's `CLAUDE.md`
points here.

## The order

Three parts, in this order:

1. **Start:** why the library exists (in general terms, no example yet), how to install it (requirements first),
   and how to set it up. The running example is introduced at the top of the set-up, just before the first code.
2. **Guide:** one section per task, in the order a reader meets them.
3. **Reference:** every option with its default, every warning or error with what to do, the limitations.

## A guide section

The heading names the task in plain words: "Show what's left", not "The Now record".

1. **When you need it:** one or two sentences.
2. **The shortest code that does it,** with what it returns in a comment: `// "5 calls · 902 left"`.
3. **Then the details:** options, edge cases, and links to the reference.

## The example

- One running example through all the docs, with real values: never "foo", "some" or "a value".
- Say once that it's only an illustration.
- Every code sample uses it, unless the section is about something else (a database, say).

## Writing

- Short sentences and plain words, in British English.
- Headings in sentence case, a few words each.
- Each fact in one place; link to it from anywhere else.
- Leave other projects' setup to their own docs, and link to them (Spring Boot's Redis setup, say).
- A diagram (Mermaid) where a flow is easier seen than read; it must read well on the site's dark pages.
- Cost lines and numbers first: "12 calls · 538 left".
