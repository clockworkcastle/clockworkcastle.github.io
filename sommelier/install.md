---
title: 'Install'
permalink: /sommelier/install/
nav_order: 1
parent: 'Sommelier'
---

# Install

{% raw %}
You need Java 21 or newer, and [Leiningen](https://leiningen.org/) to build it. It isn't published yet, so build it
from source:

```bash
lein uberjar                                  # builds target/sommelier.jar
java -jar target/sommelier.jar demo           # nappies -> wipes  (lift 8.8, right 77%, in 6% of orders)...
```

<div class="code-source">Example: <a href="/sommelier/#example">A Made-Up Shop</a></div>

`demo` needs no database of your own: it makes the example shop and prints its strongest rules.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/">&larr; Sommelier</a>
<a href="/sommelier/configuration/">Configuration &rarr;</a>
</nav>
