---
title: 'Without Spring'
permalink: /steward/set-up/without-spring/
nav_order: 7
parent: 'Set up'
grand_parent: 'Steward'
---

# Without Spring

{% raw %}
In plain Java, Dropwizard, Quarkus or any other Java app, create the `Steward` yourself and keep it for the app's
life:

```java
JdbcAllowanceStore saved = new JdbcAllowanceStore(dataSource);   // any DataSource, or new MemoryAllowanceStore()
saved.createTable();                                              // its two tables, if they aren't there
Steward steward = new Steward(List.of(new ScoresAllowance()), saved);

HttpClient scores = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);
```

Your allowance is the same class as in step 1, without `@Component`, and everything in
[Usage](/steward/usage/) works the same. Only Spring Boot apps get:

- **Allowances in `application.yaml`**
- **`@Spends`**
- **The 503** for a refused call
- **The Actuator endpoint**

Metrics work with any Micrometer registry ([Metrics](/steward/monitoring/#metrics)).
{% endraw %}
