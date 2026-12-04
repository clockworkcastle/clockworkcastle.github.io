---
title: 'Storage'
permalink: /steward/storage/
nav_order: 10
parent: 'Steward'
---

# Storage

{% raw %}
Where Steward keeps its count of what's been spent. Pick one with `steward.store`; the default is your database if
the app has one, else memory.

### In your database

```yaml
steward:
  store: database
```

The count survives a restart. Steward makes its two tables itself at start-up, if they aren't there:
`steward_allowance` (one row per allowance) and `steward_run` (what each run of an action cost, for learnt costs).
They're in `steward/schema.sql`, in the jar.

Its SQL is plain (no database-specific upserts) and it's tested on SQLite. The schema uses `TEXT` and `INTEGER`,
which SQLite and PostgreSQL accept. On a database that wants other types (MySQL, Oracle), make the tables with your
own migrations (below).

### In memory

```yaml
steward:
  store: memory
```

Nothing to set up, but a restart forgets what was spent:

- Steward catches up from the API's next answer.
- Until then, optional work waits. Normal and essential work go on.
- If the API has a usage endpoint (the example's `GET /usage`), `usage()` lets it catch up at start-up:

```java
public Count usage() {
    Usage u = usageClient.get().uri("/usage").retrieve().body(Usage.class);   // not through Steward
    return new Count(u.left(), u.limit(), u.resetsAt());
}
```

An API that says nothing about what's left is safest in the database.

### Somewhere else

Redis, a file, another service: implement `AllowanceStore` (read and write a row per allowance, record and read
runs) and make it a bean. `MemoryAllowanceStore` is a short example to start from.

### Your own migrations (Flyway, Liquibase)

Steward doesn't use Flyway or Liquibase: it makes its tables itself. This is only for an app whose own migrations
must be the only thing that changes its database:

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
{% endraw %}
