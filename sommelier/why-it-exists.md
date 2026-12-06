---
title: 'Why it exists'
permalink: /sommelier/why-it-exists/
nav_order: 2
parent: 'Sommelier'
---

# Why it exists

{% raw %}
Market basket analysis usually means a data scientist exporting data, running a notebook (Python's mlxtend, or Spark's FP-Growth) and building a pipeline around it. Shops with a developer but no data team rarely get that far.

The closest ready-made tool was the association rules function in [Apache MADlib](https://madlib.apache.org/), a Postgres extension. MADlib has since retired, and extensions like it can't be installed on most managed databases (AWS RDS, Google Cloud SQL, Azure, Supabase) anyway. Sommelier runs *outside* the database and connects with an ordinary JDBC user, so it works anywhere you can connect to.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/how-it-works/">&larr; How it works</a>
<a href="/sommelier/quick-start/">Quick start &rarr;</a>
</nav>
