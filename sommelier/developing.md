---
title: 'Developing'
permalink: /sommelier/developing/
nav_order: 13
parent: 'Sommelier'
---

# Developing

{% raw %}
```bash
lein test        # unit tests + end-to-end tests against a temporary SQLite file
lein uberjar     # target/sommelier.jar
lein run -- run --config sommelier.edn
```

| Namespace | Job |
|---|---|
| `sommelier.apriori` | The algorithm: pure functions, baskets in, rules out |
| `sommelier.config` | Reads and checks the EDN config |
| `sommelier.source` | Reads baskets from the database |
| `sommelier.sink` | Writes the rules table |
| `sommelier.core` | Library entry points: `mine` and `run!` |
| `sommelier.main` | The command line |
| `sommelier.java` | The `sommelier.Sommelier` class for Java callers |
{% endraw %}
