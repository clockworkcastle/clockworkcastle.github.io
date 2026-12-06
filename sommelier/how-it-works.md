---
title: 'How it works'
permalink: /sommelier/how-it-works/
nav_order: 1
parent: 'Sommelier'
---

# How it works

{% raw %}
```
your database ──► read baskets ──► Apriori ──► rules table ──► your app reads it with SQL
   (orders)      (mapped table     (frequent     (replaced in
                  or your query,    item sets     one transaction)
                  last N days)      → rules)
```

1. **Read:** Sommelier reads `basket, item` pairs from your database: either from a table you map in the config, or from your own SQL query. Only the last `window-days` days are read (a rolling window), so it stays fast and the rules follow what is selling now.
2. **Mine:** the [Apriori algorithm](https://en.wikipedia.org/wiki/Apriori_algorithm) finds the item sets that appear in enough baskets, then turns them into rules with support, confidence, lift, leverage and conviction.
3. **Write:** the rules replace the contents of an output table in one transaction, so your app sees either the old rules or the new ones, never half.
4. **Repeat:** run it once a day from cron, a Kubernetes CronJob or Airflow: scheduling is up to you.

The algorithm itself is well known. What Sommelier adds is everything around it: mapping to *your* schema, the rolling window, publishing safely to a table, and the measures done correctly, all out of the box.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/">&larr; Sommelier</a>
<a href="/sommelier/why-it-exists/">Why it exists &rarr;</a>
</nav>
