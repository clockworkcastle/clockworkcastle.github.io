---
title: 'How calls are counted'
permalink: /steward/how-calls-are-counted/
nav_order: 5
parent: 'Steward'
---

# How calls are counted

{% raw %}
Steward keeps its count right on its own. Read this when the numbers look wrong, or before you rely on an API that
doesn't send usage headers.

### Where "left" comes from

Steward takes what's left from the best source it has:

- **Usage headers** (the example sends them) – every answer says what's left, and Steward keeps that number, whatever
  the API charged for the call. After each call, Steward's count is the API's.
- **No headers** – Steward counts each call itself, from the declared cost and `charges()` (below). That's a guess at
  how the API counts, and it can drift ([When the count can drift](/steward/how-calls-are-counted/#when-the-count-can-drift)).
- **The usage check** (`usage()`, the example's `GET /usage`) – puts it right.

Steward asks the usage check:

- **At start-up** – when it keeps its count in memory and doesn't know.
- **When the API refuses a call.**
- **Before a decision** (a call, an estimate, how many more fit, spare capacity, a plan) – once the API's own number
  is older than `recheckAfter()`: 15 minutes by default.

It never asks for a plain read (`now`, `all`, `available`), or while answers keep bringing the API's number. If the
API bills past its free amount rather than refusing, make `recheckAfter()` a minute or two, as long as its usage check
is free.

The limit you declare works the same way: it's the fallback until the API says its own, in its headers or its usage
check. Buy a bigger plan, and Steward follows the API.

### Which answers cost

If the API says what a call cost (in its headers), Steward uses that. If not, every answer counts as the declared
cost, unless you say which answers are free:

```java
public Charges charges() { return Charges.NOT_FOR_EMPTY; }
```

- **`ALWAYS`** (default) – every answer costs.
- **`NOT_FOR_ERRORS`** – errors (4xx, 5xx) are free.
- **`NOT_FOR_EMPTY`** – empty answers (204, or no body) are free.
- **`ONLY_WITH_DATA`** – errors and empty answers are free.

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

1. **From the refusal's usage headers** – if it has them.
2. **Else from the usage check** – if there is one.
3. **Else by sending nothing** – until the refusal's `Retry-After`, or the reset.

Which answers mean "used up" is the allowance's to say. By default it's a `429` whose `Retry-After` is more than a
minute away (a shorter one is a [rate limit](/steward/rate-limits/)'s). An API that says it differently names it:

```java
public boolean usedUp(int status, Long retryAfterSeconds) { return status == 401; }   // The Odds API's way
```

### A jump in the count

When the API's count falls well beyond what Steward counted since its last answer (more than 10, or 5% of the
limit), Steward warns and logs it:

```
The API's count fell 100 more than our 1 call since its last answer: is another app using this key?
```

The usual cause is the same key in another program: a laptop and a server, a test script, a colleague. Give each its
own key if the API allows.
{% endraw %}
