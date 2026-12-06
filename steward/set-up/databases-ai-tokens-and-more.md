---
title: 'Databases, AI tokens and more'
permalink: /steward/set-up/databases-ai-tokens-and-more/
nav_order: 7
parent: 'Set up'
grand_parent: 'Steward'
---

# Databases, AI tokens and more

{% raw %}
Anything with a limit and a period fits: a free database plan's reads, an AI model's tokens a month, emails a day,
even money ("£10 a month", in pence). The limit can be the provider's, or one you set yourself on something that has
none. Here, a free database plan that allows 50,000 row reads a day:

```java
@Component
class DatabaseAllowance implements Allowance {
    public String resource() { return "football-db"; }
    public String label()  { return "Free database plan"; }
    public String unit()   { return "reads"; }
    public long limit()    { return 50_000; }
    public Period period() { return Period.DAY; }
}

List<Result> results = steward.spend("football-db", 100, () -> repo.results(team), List::size);   // the rows read
```

The cost can come from the answer, as here: at most 100 is checked before it runs, and the rows read are counted.
Priorities, actions, learnt costs and caching all work the same as for an API.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/set-up/any-method-spends/">&larr; Any method: @Spends</a>
<a href="/steward/set-up/without-spring/">Without Spring &rarr;</a>
</nav>
