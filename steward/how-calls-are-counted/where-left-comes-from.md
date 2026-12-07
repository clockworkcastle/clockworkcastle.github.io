---
title: 'Where "Left" Comes From'
permalink: /steward/how-calls-are-counted/where-left-comes-from/
nav_order: 1
parent: 'How Calls Are Counted'
grand_parent: 'Steward'
---

# Where "Left" Comes From

{% raw %}
Steward takes what's left from the best source it has:

- **[Usage Headers](/steward/set-up/allowances/usage-headers/)** (the example sends them) – every response says what's left, and Steward keeps that number, whatever
  the API charged for the call. After each call, Steward's count is the API's.
- **No headers** – Steward counts each call itself, from the declared cost and `charges()` ([Which Responses Cost](/steward/how-calls-are-counted/which-responses-cost/)). That's a guess at
  how the API counts, and it can drift ([When The Count Can Drift](/steward/how-calls-are-counted/when-the-count-can-drift/)).
- **The usage check** (`usage()`, the example's `GET /usage`) – puts it right.

<div class="tabs-begin"></div>

### In application.yaml

Its address; Steward sends a GET there (not counted as a call) and reads the response with the allowance's own
headers:

```yaml
steward:
  allowances:
    scores-api:
      headers: x-ratelimit
      usage-url: https://api.football-scores.example/usage
```

### In A Class

For a check that needs more, such as a key kept in your app's database, with a client that isn't connected to
Steward (the check isn't a call):

```java
public Count usage() {
    Usage u = usageClient.get().uri("/usage").retrieve().body(Usage.class);   // GET /usage: what the API says is left
    return new Count(u.left(), u.limit(), u.resetsAt());
}
```

<div class="tabs-end"></div>

Steward asks the usage check:

- **At start-up** – when it keeps its count in memory and doesn't know (`steward.catch-up-on-start: false` turns
  this off, for tests).
- **When the API refuses a call.**
- **Before a decision** (a call, an estimate, how many more fit, spare capacity, a plan) – once the API's own number
  is older than `recheckAfter()`: 15 minutes by default.

It never asks for a plain read (`now`, `all`, `available`), or while responses keep bringing the API's number. If the
API bills past its free amount rather than refusing, make `recheckAfter()` a minute or two, as long as its usage check
is free.

The limit you declare works the same way: it's the fallback until the API says its own, in its headers or its usage
check. Buy a bigger plan, and Steward follows the API.

### Options

| In `application.yaml` | In a class | What it sets | Required | Default |
|---|---|---|---|---|
| `recheck-after` | `recheckAfter()` | how old the API's number may get before the usage check is asked again | no | 15 minutes |
| `usage-url` | `usage()` | the API's usage endpoint, asked for its own count | no | none |
| `usage-cost` | `usageCost()` | what one usage check costs, counted each time | no | 0 |
| `steward.catch-up-on-start` | – | ask each API's usage check at start-up; `false` in tests | no | `true` |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/how-calls-are-counted/">&larr; How Calls Are Counted</a>
<a href="/steward/how-calls-are-counted/which-responses-cost/">Which Responses Cost &rarr;</a>
</nav>
