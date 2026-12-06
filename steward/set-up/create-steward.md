---
title: 'Create Steward'
permalink: /steward/set-up/create-steward/
nav_order: 1
parent: 'Set up'
grand_parent: 'Steward'
---

# Create Steward

{% raw %}
### With Spring Boot 4

There's nothing to do: adding the jar gives your app a `Steward` bean, with its tables made in
your database (or kept in memory if there isn't one). Use it wherever you need it:

```java
@Service
class Fixtures {
    private final Steward steward;

    Fixtures(Steward steward) {
        this.steward = steward;
    }
}
```

To change how it's made, in `application.yaml`:

| Property | What it does | Default |
|---|---|---|
| `steward.store` | `database` or `memory` ([Storage](/steward/storage/)) | the database, if there is one |
| `steward.create-tables` | `false`: your own migrations make its tables | `true` |
| `steward.catch-up-on-start` | ask each API's `usage()` at start-up; `false` in tests | `true` |
| `steward.pooled.user-from-principal` | run each web request as its signed-in user (pooled allowances) | `false` |

### Without Spring

In plain Java, Dropwizard, Quarkus or any other Java app, Steward's Spring dependencies are optional, so you get none
of them. Create the `Steward` yourself and keep it for the app's life:

```java
JdbcAllowanceStore saved = new JdbcAllowanceStore(dataSource);   // any DataSource, or new MemoryAllowanceStore()
saved.createTable();                                              // its tables, if they aren't there
Steward steward = new Steward(List.of(new ScoresAllowance()), saved);

HttpClient scores = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);
```

Your allowance is the class from [Declare an allowance](/steward/set-up/declare-an-allowance/), without `@Component`, and
everything in [Usage](/steward/usage/) works the same. Only Spring Boot apps get:

- **Allowances in `application.yaml`**
- **`@Spends`**
- **The 503** for a refused call
- **The Actuator endpoint**

Metrics work with any Micrometer registry ([Metrics](/steward/monitoring/#metrics)).
{% endraw %}
