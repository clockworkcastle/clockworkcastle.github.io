---
title: 'Quartermaster'
permalink: /quartermaster/
nav_order: 3
has_children: true
---

<img src="/assets/logos/quartermaster-wordmark.svg" alt="Quartermaster" height="96">

[Quartermaster on GitHub](https://github.com/clockworkcastle/quartermaster){: .btn .btn-primary }

{% raw %}
*Keeps the stores and equips every app.* Part of [Clockwork Castle](https://github.com/clockworkcastle).

The base of Java apps that run **locally on your own computer**: a Spring Boot app that only this computer can
open (127.0.0.1), with a browser UI (Thymeleaf, Bootstrap), keeping everything in **one SQLite file you choose**.

The template holds everything generic; an app built on it holds only what's its own (its pages, tables, APIs and
settings). An app gets these ready made, and kept up to date in one place:

- **Setup**: a new install's steps (General, Storage, API Keys, then the app's own).
- **Settings**: General (theme, plus the app's rows), Storage, API Keys, then the app's own cards. Reset Default Settings.
- **Storage**: one `.db` file in a place you pick, with its tables made and upgraded by Flyway, and a backup before each upgrade.
- **API keys**: a masked box with Show, Save (tries the key first) and Remove, an ⓘ pop-up and usage counts.
  Keys stay in the local database, never in a file or in git.
- **The look**: top bar, cards, pop-ups, toasts, seven colour themes, light/dark, and a UI kit with live examples.
- **A REST API** with documented JSON answers and standard errors (ProblemDetail), browsable in Swagger UI.
- **Debug tools**: request tracing (database and external calls, timed, in the browser's DevTools) and the API docs:
  on while developing, switched off for a deployed app.
- **Desktop mode**: double-click the jar and it opens the browser, with an icon by the clock. It can be packaged as a
  Windows .exe or .msi.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<span></span>
<a href="/quartermaster/quick-start/">Quick start &rarr;</a>
</nav>
