---
title: 'Roadmap'
permalink: /sommelier/roadmap/
nav_order: 11
parent: 'Sommelier'
---

# Roadmap

{% raw %}
Ideas, roughly in order:

- [ ] Container image (for Kubernetes CronJobs and Airflow) on GitHub Container Registry
- [ ] Releases: the jar on GitHub Releases; the library on [Clojars](https://clojars.org/) as `io.github.clockworkcastle/sommelier`
- [ ] Incremental item-pair counts, so simple pair rules can update without a full run
- [ ] FP-Growth as an alternative to Apriori for bigger data
- [ ] `sommelier check`: test the config and connection, and show a preview of the rules
- [ ] Export rules to Neo4j as `(item)-[:GOES_WITH {lift}]->(item)` for graph queries
- [ ] A small admin page (projects, thresholds, top rules)
- [ ] Optional push API for shops without database access (e.g. hosted platforms)
- [ ] A GraalVM native binary: one file, no Java needed
- [ ] Announce: Show HN, r/Clojure, r/PostgreSQL, Clojurians Slack, Clojure Deref
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/design-decisions/">&larr; Design decisions</a>
<a href="/sommelier/history/">History &rarr;</a>
</nav>
