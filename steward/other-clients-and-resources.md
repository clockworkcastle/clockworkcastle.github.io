---
title: 'Other clients and resources'
permalink: /steward/other-clients-and-resources/
nav_order: 4
parent: 'Steward'
---

# Other clients and resources

{% raw %}
### Any other client

For a client Steward can't plug into (a vendor's SDK, `WebClient`), wrap each call:

```java
Fixtures f = steward.spend("scores-api", 1, () -> sdk.fixtures("PL"));   // GET /fixtures/PL: checked, run, counted
```

### Any method: @Spends

Or put `@Spends` on a Spring bean's method: every call is checked and counted, as the HTTP client is. It works on a
repository, an email sender, an AI client. A call that throws spends nothing:

```java
@Spends(resource = "scores-api", cost = 1)
public Fixtures fixtures(String league) { ... }
```

### Databases, AI tokens and more

Anything with a limit and a period fits: a hosted database's row reads, an AI model's tokens a month, emails a day,
CI minutes, even money ("£5 a month", in pence). Declare it with its unit. Here, a free hosted database that allows
50,000 row reads a day:

```java
@Component
class DatabaseAllowance implements Allowance {
    public String resource() { return "football-db"; }
    public String label()  { return "Hosted database"; }
    public String unit()   { return "reads"; }
    public long limit()    { return 50_000; }
    public Period period() { return Period.DAY; }
}
```

The cost can come from the answer: here, the rows read (at most 100 checked before it runs).

```java
List<Result> results = steward.spend("football-db", 100, () -> repo.results(team), List::size);
```

Priorities, actions, learnt costs and caching all work the same as for an API.

### Without Spring Boot

Build a `Steward` yourself:

```java
AllowanceRepository saved = new AllowanceRepository(JdbcClient.create(dataSource));   // any database
saved.createTable();
Steward steward = new Steward(List.of(new ScoresAllowance()), saved);
```
{% endraw %}
