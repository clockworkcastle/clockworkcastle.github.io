---
title: 'Not just APIs'
permalink: /steward/not-just-apis/
nav_order: 13
parent: 'Steward'
---

# Not just APIs

{% raw %}
Anything with a limit and a period fits: an AI model's tokens a month, emails a day, storage reads, CI minutes, even
money ("£5 a month", in pence). Declare it with its unit, and spend through Steward around the work.

**Example: a free hosted database** that allows 50,000 row reads a day.

```java
@Component
class DatabaseAllowance implements Allowance {
    public String resource() { return "trains-db"; }
    public String label()  { return "Hosted database"; }
    public String unit()   { return "reads"; }
    public long limit()    { return 50_000; }
    public Period period() { return Period.DAY; }
}
```

Wrap the queries. The cost can come from the answer: here, the rows read.

```java
List<Departure> board = steward.spend("trains-db", 100, () -> repo.departures(station), List::size);
```

Everything else works the same:

- **Priorities:** a traveller's board is `ESSENTIAL`; the nightly stats rebuild is `OPTIONAL`, so it stops first.
- **Actions:** `steward.run(STATS_REBUILD, ...)` learns what a rebuild really reads ("about 12,000 reads").
- **Caches:** reload the timetables only when `affordable(...)` says yes.
- **The provider's own count:** if it has a usage endpoint, `usage()` reads it (providers often count rows scanned,
  not rows returned, so theirs is the truth).

**Or guard the method itself** with `@Spends`, and every call is checked and counted, as the HTTP guard does:

```java
@Spends(resource = "trains-db", cost = 1)
public List<Departure> departures(String station) { ... }
```

It works on any Spring bean's method: a repository, an email sender, an AI client. A call that throws spends
nothing. Give it its own priority with `@Spends(resource = "trains-db", priority = Priority.OPTIONAL)`.
{% endraw %}
