---
title: 'Fetching'
permalink: /steward/fetching/
nav_order: 4
parent: 'Steward'
has_children: true
---

# Fetching

{% raw %}
With the API's calls [described as an interface](#define-the-apis-endpoints), Steward knows every call your app can make: which are due,
what they'll cost and whether they fit, so estimates need no counts or costs from you, and "fetched" and "saved" stay
in step, wherever you keep the data. Your code calls `scoresApi.fixtures("PL")` as usual; the `Endpoints` bean reads,
and plans take its calls. The [Example](/steward/#example) has the whole interface with these annotations.

These are Steward's annotations, added to the methods of Spring's interface, as `@Cacheable` or `@Transactional` are
added to a method: Spring reads its own (the path, the parameters) and Steward reads its own. Without them, the
interface is a plain Spring client whose calls are still checked and counted.

```java
endpoints.read(ScoresApi::fixtures, "PL", () -> fixtures.findByLeague("PL"));   // fetches first only if due
steward.plan().add(endpoints.calls(ScoresApi::fixtures)).estimate();           // "2 calls · 902 remaining · fits 451 times"
```
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/usage-level/">&larr; Usage Level</a>
<a href="/steward/fetching/each-calls-values/">Each Call's Values &rarr;</a>
</nav>
