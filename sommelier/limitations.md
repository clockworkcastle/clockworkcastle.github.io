---
title: 'Limitations'
permalink: /sommelier/limitations/
nav_order: 5
parent: 'Sommelier'
---

# Limitations

{% raw %}
Where Sommelier falls short, and what to do about it:

- **Apriori only** – fast enough for a 30–90 day window, but slow on years of data or very large shops. Keep the window
  short, or raise `:min-support`.
- **A whole run each time** – every run reads the window again; there's no updating the rules as orders come in.
- **Not published yet** – there's no jar to download, library on Clojars or container image: build it from source.
- **Your database only** – it needs a JDBC connection to where the baskets are. A hosted shop with no database access
  can't use it.
- **Item to item** – rules link items, not people: there's no "for this customer".
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/troubleshooting/">&larr; Troubleshooting</a>
<a href="/sommelier/example-projects/">Example Projects &rarr;</a>
</nav>
