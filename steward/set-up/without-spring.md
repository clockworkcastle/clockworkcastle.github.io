---
title: 'Without Spring'
permalink: /steward/set-up/without-spring/
nav_order: 8
parent: 'Set up'
grand_parent: 'Steward'
---

# Without Spring

{% raw %}
In plain Java, Dropwizard, Quarkus or any other Java app, Steward's Spring dependencies are optional, so you get none
of them, and nothing is made for you. The same three steps, wired by hand, once, kept for the app's life:

```java
JdbcAllowanceStore saved = new JdbcAllowanceStore(dataSource);   // where the count is kept: any DataSource,
saved.createTable();                                              //   or new MemoryAllowanceStore()
Steward steward = new Steward(List.of(new ScoresAllowance()), saved);   // your allowances, without @Component

HttpClient scores = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);   // 1 call each
```

A refused call still throws `Steward.Refused`, and everything in [Usage](/steward/usage/) works the same. Only Spring Boot apps
get:

- **Allowances in `application.yaml`**
- **`@Spends`**
- **The 503** for a refused call
- **The Actuator endpoint**

Metrics work with any Micrometer registry ([Metrics](/steward/monitoring/#metrics)).
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/set-up/databases-ai-tokens-and-more/">&larr; Databases, AI tokens and more</a>
<a href="/steward/usage/">Usage &rarr;</a>
</nav>
