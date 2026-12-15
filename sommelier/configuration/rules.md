---
title: 'Rules'
permalink: /sommelier/configuration/rules/
nav_order: 2
parent: 'Configuration'
grand_parent: 'Sommelier'
---

# Rules

{% raw %}
How far back to read, and which rules are strong enough to keep:

<div class="code-tabs-begin"></div>

```clojure
{:window-days 90                              ; only baskets from the last 90 days (nil: all of them)
 :date-type :timestamp                        ; :text if dates are stored as text, common in SQLite
 :min-support 0.01                            ; an item set must be in at least 1% of baskets
 :min-confidence 0.2                          ; a rule must be right at least 20% of the time
 :max-size 3}                                 ; the largest item set: 3 allows {pasta "pasta sauce"} -> {parmesan}
```

<div class="code-source">Example: <a href="/sommelier/#example">A Made-Up Shop</a></div>

#### Options

| Option | What it sets | Required | Default |
|---|---|---|---|
| `:date-type` | how the cut-off is compared: `:timestamp`, or `:text` for ISO dates stored as text | no | `:timestamp` |
| `:max-size` | the largest item set, 2 or more | no | `3` |
| `:min-confidence` | the least share of the time a rule must be right | no | `0.2` |
| `:min-support` | the least share of baskets an item set must be in | no | `0.01` |
| `:window-days` | how many days back to read; `nil` reads everything | no | `90` |

<div class="code-tabs-end"></div>
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/configuration/source/">&larr; Source</a>
<a href="/sommelier/configuration/output/">Output &rarr;</a>
</nav>
