---
title: 'What counts'
permalink: /steward/what-counts/
nav_order: 9
parent: 'Steward'
---

# What counts

{% raw %}
If the API says what a call cost (in its headers), Steward uses that. If not, say what it charges for:

```java
public Charges charges() { return Charges.NOT_FOR_EMPTY; }
```

| | Free |
|---|---|
| `ALWAYS` (default) | nothing |
| `NOT_FOR_ERRORS` | errors (4xx, 5xx) |
| `NOT_FOR_EMPTY` | empty answers (204, or no body) |
| `ONLY_WITH_DATA` | errors and empty answers |

When only your app can tell, count from the answer:

```java
steward.spend("trains-api", 1, () -> client.departures(station), board -> board.isEmpty() ? 0 : 1);
```

A `429 Too Many Requests` never counts: the call was refused, not used.
{% endraw %}
