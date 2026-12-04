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
    E --> F["Put right by the usage check:<br/>asked again when the number is 15 minutes old"]
    F --> C
```

What can put it out of step, and what puts it right:

| What happens | API sends usage headers | API sends none |
|---|---|---|
| The API doesn't charge for some answers (empty, errors, a free endpoint) | in sync: its header says so | drifts, unless `charges()` matches the API's rules |
| A call made without Steward (no interceptor on that client) | put right by the next counted answer | put right by the next usage check |
| Another app uses the same key | put right by the next answer, with a warning | put right by the next usage check |
| The day or month starts again | in sync | Steward starts again at the declared period |
| A restart, count kept in memory | the next answer, or the usage check at start-up | the usage check at start-up |

An API with neither usage headers nor a usage check can only be counted by Steward. Give it the right `charges()`,
and keep its key to this app.

### When the API refuses a call

Sometimes Steward thinks there's room and the API says no: another app used the rest, or the count drifted. Steward
doesn't count the refused call, and puts its count right straight away:

1. from the refusal's usage headers, if it has them;
2. else from the usage check, if there is one;
3. else by sending nothing more until the refusal's `Retry-After`, or the reset.

Which answers mean "used up" is the allowance's to say. By default it's a `429` whose `Retry-After` is more than a
minute away (a shorter one is a [rate limit](/steward/rate-limits/)'s). An API that says it differently names it:

```java
public boolean usedUp(int status, Long retryAfterSeconds) { return status == 401; }   // The Odds API's way
```

### A jump in the count

If the API's count falls well beyond what Steward counted since its last answer (more than 10, or 5% of the
limit), Steward warns, and logs it: "The API's count fell 100 more than our 1 call since its last answer: is another
app using this key?" The usual cause is the same key in another program: a laptop and a server, a test script, a
colleague. Give each its own key if the API allows.
{% endraw %}
