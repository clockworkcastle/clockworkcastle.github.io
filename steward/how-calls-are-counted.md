---
title: 'How calls are counted'
permalink: /steward/how-calls-are-counted/
nav_order: 7
parent: 'Steward'
---

# How calls are counted

{% raw %}
If the API says what a call cost (in its headers), Steward uses that. If not, every answer counts as the declared
cost, unless you say which answers are free:

```java
public Charges charges() { return Charges.NOT_FOR_EMPTY; }
```

| `charges()` | Free |
|---|---|
| `ALWAYS` (default) | nothing |
| `NOT_FOR_ERRORS` | errors (4xx, 5xx) |
| `NOT_FOR_EMPTY` | empty answers (204, or no body) |
| `ONLY_WITH_DATA` | errors and empty answers |

When only your app can tell, count from the answer:

```java
steward.spend("scores-api", 1, () -> client.results(team), r -> r.isEmpty() ? 0 : 1);
```

A `429 Too Many Requests` never counts: the call was refused, not used.

### When the count can drift

Steward's count is only as good as what it can see. Where the number comes from after each answer:

```mermaid
flowchart TD
    A[An answer comes back] --> B{Usage headers?}
    B -->|yes| C["Keep the API's number<br/>(in sync)"]
    B -->|no| D["Count it ourselves:<br/>declared cost and charges()"]
    D --> E["A guess at how the API counts<br/>(can drift)"]
    E --> F["Corrected only by the API's usage endpoint:<br/>steward.catchUp(...)"]
    F --> C
```

What can put it out of step, and what puts it right:

| What happens | API sends usage headers | API sends none |
|---|---|---|
| The API doesn't charge for some answers (empty, errors, a free endpoint) | in sync: its header says so | drifts, unless `charges()` matches the API's rules |
| A call made without Steward (no interceptor on that client) | put right by the next counted answer | drifts until a usage check |
| Another app uses the same key | put right by the next answer; out of date in between; a warning if it keeps happening | drifts until a usage check |
| The day or month starts again | in sync | Steward starts again at the declared period |
| A restart, count kept in memory | the next answer, or the usage check at start-up | the usage check at start-up |

Steward only asks the usage endpoint at start-up (in memory) or when you call `catchUp`. For an API without usage
headers, or a key another app shares, check it yourself on a schedule:

```java
@Scheduled(fixedDelay = 15, timeUnit = TimeUnit.MINUTES)
void checkUsage() {
    steward.catchUp("scores-api");   // GET /usage: free, and not counted
}
```
{% endraw %}
