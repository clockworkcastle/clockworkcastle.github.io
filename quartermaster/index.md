---
title: 'Quartermaster'
permalink: /quartermaster/
nav_order: 3
has_children: true
has_toc: false
---

<img src="/assets/logos/quartermaster-wordmark.svg" alt="Quartermaster" height="96">

[Quartermaster on GitHub](https://github.com/clockworkcastle/quartermaster){: .btn .btn-primary }

{% raw %}
*Keeps the stores and equips every app.* Quartermaster is part of [Clockwork Castle](https://github.com/clockworkcastle).

**Start:** [Install](/quartermaster/install/) · [Configuration](/quartermaster/configuration/)<br>
**Guide:** [Usage](/quartermaster/usage/) ([Your App's Pieces](/quartermaster/usage/app-pieces/) · [Pages And The Kit](/quartermaster/usage/pages-and-the-kit/) · [REST API](/quartermaster/usage/rest-api/) · [API Allowances](/quartermaster/usage/api-allowances/)) · [Troubleshooting](/quartermaster/troubleshooting/) · [Testing](/quartermaster/testing/) · [Desktop And Packaging](/quartermaster/packaging/)<br>
**More:** [Limitations](/quartermaster/limitations/) · [Example Projects](/quartermaster/example-projects/)

### Overview

#### What It Is

Quartermaster is the base of Java apps that run **on your own computer**: a Spring Boot app that only this computer
can open, with pages in the browser, keeping everything in **one SQLite file you choose**. It holds everything an app
like that needs and that isn't about any one app; an app built on it holds only its own pages, tables, APIs and
settings. Use it to:

- Build a personal tool that keeps its data on your own computer, not in someone's cloud.
- Give several such tools the same Setup, Settings, look and storage, kept up to date in one place.
- Hand a tool to someone else as a Windows program, with its own Java.

#### What It Isn't

- **A server for many people.** It listens on 127.0.0.1 only, for one person on one computer.
- **A new framework.** An app is a Spring Boot app; Quartermaster adds its pieces as beans, and an app adds its own
  the same way, never by copying or editing the template's code.

### Features

- **[Setup](/quartermaster/usage/app-pieces/)** – a new install's steps: General, Storage, API Keys, then the app's own.
- **[Settings](/quartermaster/configuration/settings/)** – General (theme, plus the app's rows), Storage, API Keys, then the
  app's own cards, and Reset Default Settings.
- **[Storage](/quartermaster/configuration/storage/)** – one `.db` file in a place you pick, its tables made and upgraded by
  Flyway, with a copy made before each upgrade.
- **[API Keys](/quartermaster/usage/app-pieces/#an-api-the-app-needs-a-key-for)** – a masked box with Show, Save (which tries
  the key first) and Remove, and usage counts. Keys stay in the local database, never in a file or in git.
- **[The Look](/quartermaster/usage/pages-and-the-kit/)** – top bar, cards, pop-ups, toasts, seven colour themes, light and
  dark, and a kit of pieces with live examples.
- **[A REST API](/quartermaster/usage/rest-api/)** – documented JSON responses and standard errors (ProblemDetail), in Swagger UI.
- **[Debug Tools](/quartermaster/troubleshooting/)** – request tracing (database and outside calls, timed, in the browser's
  DevTools) and the API docs: on while developing, left out of a deployed app.
- **[Desktop Mode](/quartermaster/packaging/)** – double-click the jar and it opens the browser, with an icon by the clock; it
  can be packaged as a Windows `.exe` or `.msi`.

### How It Works

The template's jar on an app's classpath switches it on (Spring Boot auto-configuration), and its beans sit beside the
app's own. On every request:

1. **Ready?** – until the app is set up (a storage place chosen, every API key saved, every `ReadyCheck` passing), its
   pages go to Setup.
2. **The app's code** – its controller, service and repository, as in any Spring app.
3. **One connection** – every repository call holds SQLite's one connection for its whole length, and is traced by
   name.
4. **The page or the response** – drawn with what every page shares (name, theme, menu, slots), or JSON with standard
   errors.

```mermaid
flowchart LR
    subgraph App["An app (the Notes app)"]
        AC[Its controllers and pages]
        AS[Its services]
        AR[Its repositories]
        AB["Beans: NavItem, ApiKey, AppSetting, UiSlot..."]
    end
    subgraph Template["The template (Quartermaster)"]
        TP[Setup, Settings, Home, the kit]
        TR[Store: SQLite + Flyway]
        TD[Tracing, API docs, errors]
    end
    AB -- found by type --> TP
    AC --> AS --> AR --> TR
    AR -. traced by name .-> TD
```

### Example

Every example in these docs is one made-up app built on Quartermaster: **Notes**, which keeps your notes on your
computer. It's published as `yourname`, opens at `/notes` on port 8601, and keeps its notes in one table:

| Column | What it is |
|---|---|
| `id` | The note |
| `title` | Its title |
| `body` | What it says |
| `saved_at` | When it was last saved |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<span></span>
<a href="/quartermaster/install/">Install &rarr;</a>
</nav>
