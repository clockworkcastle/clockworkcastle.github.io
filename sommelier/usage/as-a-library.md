---
title: 'As A Library'
permalink: /sommelier/usage/as-a-library/
nav_order: 3
parent: 'Usage'
grand_parent: 'Sommelier'
---

# As A Library

{% raw %}
The command line runs a library you can call yourself:

<div class="tabs-begin"></div>

### Clojure

<div class="code-tabs-begin"></div>

```clojure
(require '[sommelier.core :as sommelier])

(sommelier/mine [#{"beer" "crisps"} #{"pasta" "pasta sauce"} #{"beer" "crisps" "milk"}]
                {:min-support 0.3 :min-confidence 0.5})
;; => {:baskets 3, :itemsets {...}, :rules [{:antecedent [...], :consequent [...], :lift ..., ...}]}

(sommelier/run! (sommelier.config/load-file! "sommelier.edn"))   ; the whole job, as the command line runs it
```

<div class="code-source">Example: <a href="/sommelier/#example">A Made-Up Shop</a></div>

#### Functions

| Function | Takes | What it does |
|---|---|---|
| `sommelier.config/load-file!` | a config file's path | Reads and checks it, and fails listing every problem |
| `sommelier.core/mine` | baskets (sets of items), and the rules' options | Finds the rules, with no database |
| `sommelier.core/run!` | a config | Runs the whole job: read, mine, write |

<div class="code-tabs-end"></div>

### Java

Java calls it through the `sommelier.Sommelier` class, like any other jar. In a Spring app, call `Sommelier.run(...)`
from a `@Scheduled` method instead of running the command line:

<div class="code-tabs-begin"></div>

```java
import sommelier.Sommelier;

Map<String, Object> summary = Sommelier.run("sommelier.edn");             // the whole job

List<Map<String, Object>> rules = Sommelier.mine(
        List.of(List.of("beer", "crisps"), List.of("pasta", "pasta sauce")),
        0.3, 0.5, 3);                                                     // min support, min confidence, max size
```

<div class="code-source">Example: <a href="/sommelier/#example">A Made-Up Shop</a></div>

#### Methods

| Method | Takes | What it does |
|---|---|---|
| `Sommelier.mine` | baskets, min support, min confidence, max size | Finds the rules, with no database |
| `Sommelier.run` | a config file's path | Runs the whole job, and returns what it did |

<div class="code-tabs-end"></div>

<div class="tabs-end"></div>
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/usage/read-the-rules/">&larr; Read The Rules</a>
<a href="/sommelier/troubleshooting/">Troubleshooting &rarr;</a>
</nav>
