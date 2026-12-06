---
title: 'Layout'
permalink: /quartermaster/layout/
nav_order: 2
parent: 'Quartermaster'
---

# Layout

{% raw %}
```
src/main/java/io/github/clockworkcastle/quartermaster/
  LocalApp, AppInfo, LocalAppAutoConfiguration   starting the app; who it is; what the template adds to it
  config/        DebugProperties (local-app.debug)
  controller/    Home, Gallery, Settings, AppSettings, AppStatus: pages and /api endpoints
  service/       Settings, ApiKeys, StorageService, SetupState, AppSettings
  repository/    Store (SQLite, Flyway), Sql, SettingsRepository, RepositorySupport, AppSchema, StorageLocation
  model/         SettingsApi (JSON answers), Theme, ApiKey, AppSetting, NavItem, UiSlot, ReadyCheck...
  web/           PageModel, SetupGate, ApiErrors, UiSlots
  debug/         Tracing, ServerTiming, ApiCalls, ApiDocs
  desktop/       DesktopMode
  api/           ApiAnswer, Meta, Items, Page: the one format for /api answers (D21)
src/main/java/io/github/clockworkcastle/quartermasterdemo/    the template on its own (mvn spring-boot:run)
src/main/resources/
  db/local-app/                                   the template's Flyway migrations
  templates/core/, static/core/                   its pages, styles, scripts and Bootstrap
parent/pom.xml                                    the parent pom apps use
```
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/quartermaster/quick-start/">&larr; Quick Start</a>
<a href="/quartermaster/api-allowance/">API Allowances (Steward) &rarr;</a>
</nav>
