---
title: 'Where it keeps its numbers'
permalink: /steward/where-it-keeps-its-numbers/
nav_order: 12
parent: 'Steward'
---

# Where it keeps its numbers

{% raw %}
In your database by default (it makes its tables), or in memory:

```yaml
steward:
  store: memory   # or database; default: the database if there is one
```

**In memory**, a restart forgets what was spent:

- Steward catches up from the API's next answer.
- Until then, optional work waits. Normal and essential work go on.
- If the API has a usage endpoint, say how to ask, and it catches up at start-up:

```java
public Count usage() {
    Usage u = usageClient.get().uri("/usage").retrieve().body(Usage.class);   // not through the guard
    return new Count(u.left(), u.limit(), u.resetsAt());
}
```

An API that says nothing at all is safest in the database. In your app's tests, turn the start-up check off, so
no real API is called:

```yaml
steward:
  catch-up-on-start: false
```

### Its tables

Two tables: `steward_allowance` (one row per API) and `steward_run` (what each run of an action cost). They're in
`steward/schema.sql`, in the jar.

**Steward makes them itself** at start-up, if they aren't there. Nothing to do.

Steward is tested on SQLite, and its SQL is plain (no database-specific upserts). The schema uses `TEXT` and
`INTEGER`, which SQLite and PostgreSQL accept. On a database that wants other types (MySQL, Oracle), make the tables
with your own migrations, as below.

### Using Flyway or Liquibase

If your app's migrations should be the only thing changing its database, make the tables there instead. Say a
football app uses Steward directly, with Flyway:

1. Copy `steward/schema.sql` from the jar into a migration: `src/main/resources/db/migration/V7__steward.sql`.
2. Tell Steward not to make them:

   ```yaml
   steward:
     create-tables: false
   ```

3. Add a test that fails if a new Steward adds to its tables, so an upgrade can't slip by:

   ```java
   @Test
   void ourMigrationMakesStewardsTables() throws IOException {
       assertThat(sql("/db/migration/V7__steward.sql")).isEqualTo(sql("/steward/schema.sql"));
   }

   String sql(String file) throws IOException {   // without comments and spacing
       try (InputStream in = getClass().getResourceAsStream(file)) {
           return new String(in.readAllBytes(), UTF_8).replaceAll("--[^\\n]*", "").replaceAll("\\s+", " ").trim();
       }
   }
   ```

When it fails, add a migration with what's new (`V8__steward_more.sql`) and compare both. Steward only ever adds
tables or columns; it never changes or removes them.

[Quartermaster](https://github.com/clockworkcastle/quartermaster) does exactly this (`V2__steward.sql`,
`V3__steward_runs.sql`, and `StewardTableTest`).

---
{% endraw %}
