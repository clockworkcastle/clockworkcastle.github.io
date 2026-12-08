---
title: 'Your Own Migrations (Flyway, Liquibase)'
permalink: /steward/storage/your-own-migrations-flyway-liquibase/
nav_order: 4
parent: 'Storage'
grand_parent: 'Steward'
---

# Your Own Migrations (Flyway, Liquibase)

{% raw %}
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
tables or columns; it never changes or removes them. 0.12 added `steward_fetch`, its note of when each
[endpoint](/steward/apis/endpoints/) call was fetched: if your app ever wipes its data, empty `steward_fetch` too, or those calls
look fresh while their data is gone.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/storage/somewhere-else/">&larr; Somewhere Else</a>
<a href="/steward/monitoring/">Monitoring &rarr;</a>
</nav>
