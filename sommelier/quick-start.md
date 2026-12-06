---
title: 'Quick start'
permalink: /sommelier/quick-start/
nav_order: 3
parent: 'Sommelier'
---

# Quick start

{% raw %}
You need Java 21+ (and [Leiningen](https://leiningen.org/) to build from source).

**Try it first** on a made-up shop: 1,000 orders where some items clearly go together. It needs no database of your
own and prints the strongest rules (the database it makes, `sommelier-demo.db`, is yours to open and explore):

```bash
lein uberjar                                  # builds target/sommelier.jar
java -jar target/sommelier.jar demo           # nappies -> baby wipes  (lift 8.8, right 77%, in 6% of orders)...
```

Then on your own database:

```bash
cp sommelier.example.edn sommelier.edn        # then edit it
export SOMMELIER_DB_URL='jdbc:postgresql://localhost:5432/shop?user=reader&password=...'
java -jar target/sommelier.jar run            # run once
```

Then, in your app:

```sql
SELECT consequent, confidence, lift
FROM sommelier_rules
WHERE antecedent = '["beer"]'
ORDER BY lift DESC
LIMIT 5;
```
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/why-it-exists/">&larr; Why it exists</a>
<a href="/sommelier/configuration/">Configuration &rarr;</a>
</nav>
