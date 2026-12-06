---
title: 'Design Decisions'
permalink: /sommelier/design-decisions/
nav_order: 10
parent: 'Sommelier'
---

# Design Decisions

{% raw %}
- **A tool, not a service.** Sommelier runs on *your* data, on *your* schedule, and writes to *your* database, in the same family as Flyway or dbt. The interface is "SQL in, table out" rather than an HTTP API.
- **Outside the database, not an extension.** Works on managed databases and on any database with a JDBC driver.
- **A rolling window, not all history.** Keeps runs fast and storage bounded, and the rules follow current trends.
- **Apriori first.** Easy to understand and explain, and fast enough for a 30–90 day window. FP-Growth (same rules, faster) can be added behind the same function later.
- **One language.** Clojure throughout: the job is mostly transforming data (baskets → counts → rules), which Clojure is good at.
- **Support done right.** A rule's support is the share of baskets containing *both* sides together. v1 used `min(support(A), support(C))`, which overstated every measure for weakly linked items.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/use-cases/">&larr; Use Cases</a>
<a href="/sommelier/roadmap/">Roadmap &rarr;</a>
</nav>
