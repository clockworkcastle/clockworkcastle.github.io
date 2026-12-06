---
title: 'Storage'
permalink: /steward/storage/
nav_order: 6
parent: 'Steward'
---

# Storage

{% raw %}
Where Steward keeps its count of what's been spent:

- **[In your database](/steward/storage/#in-your-database)** – survives a restart. The default when the app has one.
- **[In memory](/steward/storage/#in-memory)** – nothing to set up, but a restart forgets.
- **[Somewhere else](/steward/storage/#somewhere-else)** – Redis, a file, another service.

In a Spring Boot app, pick with `steward.store`. Without Spring, pass the store to `new Steward(...)`.

### In your database

```yaml
steward:
  store: database
```

Steward makes its tables itself at start-up, if they aren't there:

- **`steward_allowance`** – one row per allowance.
- **`steward_run`** – what each run of an action cost, for learnt costs.
- **`steward_share`** – each person's spend on a pooled allowance this period (an id the app passes, not personal data).
- **`steward_period`** – each period as it ended (spent, refused, when it ran out), for the "keeps running out" warning.

They're in `steward/schema.sql`, in the jar. The SQL is plain (no database-specific upserts) and tested on SQLite. The
schema uses `TEXT` and `INTEGER`, which SQLite and PostgreSQL accept. On a database that wants other types (MySQL,
Oracle), make the tables with [your own migrations](/steward/storage/#your-own-migrations-flyway-liquibase).

### In memory

```yaml
steward:
  store: memory
```

A restart forgets what was spent, so:

- **Steward catches up** from the API's next answer, or at start-up if the API has a usage check.
- **Until then, optional work waits.** Normal and essential work go on.

An API that says nothing about what's left is safest in the database.

### Somewhere else

Implement `AllowanceStore` (read and write a row per allowance, record and read runs) and make it a bean.
`MemoryAllowanceStore` is a short example to start from.

### Your own migrations (Flyway, Liquibase)

Steward makes its tables itself; it doesn't use Flyway or Liquibase. This is only for an app whose own migrations
must be the only thing that changes its database:

1. **Copy** – `steward/schema.sql` from the jar into a migration: `src/main/resources/db/migration/V7__steward.sql`.
2. **Turn Steward's off** – so it doesn't make them:

   ```yaml
   steward:
     create-tables: false
   ```

3. **Test it** – a test that fails if a new Steward adds to its tables, so an upgrade can't slip by:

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

When the test fails, add a migration with what's new (`V8__steward_more.sql`) and compare both. Steward only ever adds
tables or columns; it never changes or removes them.
{% endraw %}
