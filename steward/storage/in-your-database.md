---
title: 'In Your Database'
permalink: /steward/storage/in-your-database/
nav_order: 1
parent: 'Storage'
grand_parent: 'Steward'
---

# In Your Database

{% raw %}
<div class="tabs-begin"></div>

### In application.yaml

```yaml
steward:
  store: database
```

### Without Spring

```java
JdbcAllowanceStore store = new JdbcAllowanceStore(dataSource);   // any DataSource
store.createTable();                                              // its tables, if they aren't there
Steward steward = new Steward(allowances, store);
```

<div class="tabs-end"></div>

Steward makes its tables itself at start-up, if they aren't there:

- **`steward_allowance`** – one row per allowance.
- **`steward_run`** – what each run of an action cost, for the actual cost.
- **`steward_share`** – each person's spend on a pooled allowance this period (an id the app passes, not personal data).
- **`steward_period`** – each period as it ended (spent, refused, when it ran out), for the "keeps running out" warning.
- **`steward_fetch`** – when each [endpoint](/steward/apis/endpoints/) call was last fetched and saved, so it's due again only after
  its `fresh-for` (the call as "ScoresApi.fixtures(PL)", never with an API key).

They're in `steward/schema.sql`, in the jar. The SQL is plain (no database-specific upserts) and tested on SQLite. The
schema uses `TEXT` and `INTEGER`, which SQLite and PostgreSQL accept. On a database that wants other types (MySQL,
Oracle), make the tables with [your own migrations](/steward/storage/your-own-migrations-flyway-liquibase/).
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/storage/">&larr; Storage</a>
<a href="/steward/storage/in-memory/">In Memory &rarr;</a>
</nav>
