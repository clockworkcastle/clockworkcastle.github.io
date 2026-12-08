---
title: 'When It''s Due'
permalink: /steward/fetching/when-its-due/
nav_order: 2
parent: 'Fetching'
grand_parent: 'Steward'
---

# When It's Due

{% raw %}
A call is due when it's never been fetched, when its data has gone stale, or when its `has` check says the data is gone.
When it goes stale is on the endpoint, with `@StaleAfter`: a duration (`6h`, `30m`, `1d`) or
`forever`. With none, every call is due.

```java
@GetExchange("/fixtures/{league}")
@StaleAfter("6h")                                    // fetched within 6 hours: not due
List<Fixture> fixtures(@PathVariable String league);

@GetExchange("/results/{league}")
@StaleAfter("forever")                               // last season never changes
Results results(@PathVariable String league, @RequestParam int page);
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

To change it without a rebuild (busier on match days, say), an allowance's `fetch` rule overrides it, by path:

```yaml
steward:
  allowances:
    scores-api:
      fetch:
        - path: /fixtures/**
          stale-after: 30m
```

Staleness that needs logic, such as "a past season never changes", is a `StalenessPolicy` bean, asked before both.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/fetching/each-calls-values/">&larr; Each Call's Values</a>
<a href="/steward/fetching/keeping-the-data/">Keeping The Data &rarr;</a>
</nav>
