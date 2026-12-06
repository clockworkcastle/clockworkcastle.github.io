---
title: 'Using it as a library'
permalink: /sommelier/using-it-as-a-library/
nav_order: 8
parent: 'Sommelier'
---

# Using it as a library

{% raw %}
Most people will use the CLI, but the core is a library.

**Clojure:**

```clojure
(require '[sommelier.core :as sommelier])

(sommelier/mine [#{"beer" "chips"} #{"beer" "nuts"} #{"beer" "chips" "nuts"}]
                {:min-support 0.3 :min-confidence 0.5})
;; => {:baskets 3, :itemsets {...}, :rules [{:antecedent [...], :consequent [...], :lift ..., ...}]}

(sommelier/run! (sommelier.config/load-file! "sommelier.edn"))   ; the whole job
```

**Java (Spring Boot included):** Clojure compiles to normal JVM classes, so Java can call Sommelier like any other jar through the `sommelier.Sommelier` class:

```java
import sommelier.Sommelier;

Map<String, Object> summary = Sommelier.run("sommelier.edn");

List<Map<String, Object>> rules = Sommelier.mine(
    List.of(List.of("beer", "chips"), List.of("beer", "nuts")),
    0.3, 0.5, 3);   // min support, min confidence, max size
```

In a Spring app you could call `Sommelier.run(...)` from a `@Scheduled` method instead of running the CLI.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/what-the-numbers-mean/">&larr; What the numbers mean</a>
<a href="/sommelier/use-cases/">Use cases &rarr;</a>
</nav>
