---
title: 'How Calls Are Counted'
permalink: /steward/reference/how-calls-are-counted/
nav_order: 1
parent: 'Reference'
grand_parent: 'Steward'
---

# How Calls Are Counted

{% raw %}
Steward keeps its count right on its own. Read this when the numbers look wrong, or before you rely on an API that
doesn't send usage headers.

### Where "Remaining" Comes From

Steward takes what's remaining from the best source it has:

- **[Usage Headers](/steward/apis/allowances/usage-headers/)** (the example sends them) – every response says what's remaining, and Steward keeps that number, whatever
  the API charged for the call. After each call, Steward's count is the API's.
- **No headers** – Steward counts each call itself, from your estimated cost and [`charges()`](/steward/reference/how-calls-are-counted/#which-responses-cost). That's a guess at
  how the API counts, and it can [drift](/steward/reference/how-calls-are-counted/#when-the-count-can-drift).
- **The usage check** (`usage()`, the example's `GET /usage`) – puts it right.

<div class="tabs-begin"></div>

#### In application.yaml

Its address; Steward sends a GET there (not counted as a call) and reads the response with the allowance's own
headers:

<div class="code-tabs-begin"></div>

```yaml
steward:
  allowances:
    scores-api:
      headers: x-ratelimit
      usage-url: https://api.football-scores.example/usage
```

##### Options

| In `application.yaml` | What it sets | Required | Default |
|---|---|---|---|
| `recheck-after` | how old the API's number may get before the usage check is asked again | no | 15 minutes |
| `steward.catch-up-on-start` | ask each API's usage check at start-up; `false` in tests | no | `true` |
| `usage-cost` | what one usage check costs, counted each time | no | 0 |
| `usage-url` | the API's usage endpoint, asked for its own count | no | none |

<div class="code-tabs-end"></div>

#### In A Class

For a check that needs more, such as a key kept in your app's database, with a client that isn't connected to
Steward (the check isn't a call):

<div class="code-tabs-begin"></div>

```java
public Count usage() {
    Usage u = usageClient.get().uri("/usage").retrieve().body(Usage.class);   // GET /usage: what the API says is remaining
    return new Count(u.remaining(), u.limit(), u.resetsAt());
}
```

##### Options

| In a class | What it sets | Required | Default |
|---|---|---|---|
| `recheckAfter()` | how old the API's number may get before the usage check is asked again | no | 15 minutes |
| `usage()` | the API's usage endpoint, asked for its own count | no | none |
| `usageCost()` | what one usage check costs, counted each time | no | 0 |

<div class="code-tabs-end"></div>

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

### Which Responses Cost

If the API says what a call cost (in its headers), Steward uses that. If not, every response counts as your estimated
cost, unless you say which responses are free:

<div class="tabs-begin"></div>

#### In application.yaml

<div class="code-tabs-begin"></div>

```yaml
steward:
  allowances:
    scores-api:
      charges: not-for-empty     # empty responses (204, or no body) are free
```

##### Options

| In `application.yaml` | What it sets | Required | Default |
|---|---|---|---|
| `charges` | which responses cost: `always`, `not-for-errors`, `not-for-empty`, `only-with-data` | no | `always` |

<div class="code-tabs-end"></div>

#### In A Class

<div class="code-tabs-begin"></div>

```java
public Charges charges() { return Charges.NOT_FOR_EMPTY; }
```

##### Options

| In a class | What it sets | Required | Default |
|---|---|---|---|
| `charges()` | which responses cost: `always`, `not-for-errors`, `not-for-empty`, `only-with-data` | no | `always` |

<div class="code-tabs-end"></div>

<div class="tabs-end"></div>

- **`ALWAYS`** (default) – every response costs.
- **`NOT_FOR_ERRORS`** – errors (4xx, 5xx) are free.
- **`NOT_FOR_EMPTY`** – empty responses (204, or no body) are free.
- **`ONLY_WITH_DATA`** – errors and empty responses are free.

When only your app can tell, count from the response:

```java
steward.call("scores-api").costAtMost(1).run(() -> client.results(team), r -> r.isEmpty() ? 0 : 1);
```

A `429 Too Many Requests` never counts: the call was refused, not used.

### When The Count Can Drift

Steward's count is only as good as what it can see. Where the number comes from after each response:

```mermaid
flowchart TD
    A[A response comes back] --> B{Usage headers?}
    B -->|yes| C["Keep the API's number<br/>(in sync)"]
    B -->|no| D["Count it ourselves:<br/>estimated cost and charges()"]
    D --> E["A guess at how the API counts<br/>(can drift)"]
    E --> F["Put right by the usage check:<br/>asked again when the number is 15 minutes old"]
    F --> C
```

What can put it out of step, and what puts it right:

| What happens | API sends usage headers | API sends none |
|---|---|---|
| The API doesn't charge for some responses (empty, errors, a free endpoint) | in sync: its header says so | drifts, unless `charges()` matches the API's rules |
| A call made without Steward (no interceptor on that client) | put right by the next counted response | put right by the next usage check |
| Another app uses the same key | put right by the next response, with a warning | put right by the next usage check |
| The day or month starts again | in sync | Steward starts again at the declared period |
| A restart, count kept in memory | the next response, or the usage check at start-up | the usage check at start-up |

An API with neither usage headers nor a usage check can only be counted by Steward. Give it the right `charges()`,
and keep its key to this app.

### When The API Refuses A Call

Sometimes Steward thinks there's room and the API says no: another app used the rest, or the count drifted. Steward
doesn't count the refused call, and puts its count right straight away:

1. **From the refusal's usage headers** – if it has them.
2. **Else from the usage check** – if there is one.
3. **Else by sending nothing** – until the refusal's `Retry-After`, or the reset.

Which responses mean "used up" is the allowance's to say. By default it's a `429` whose `Retry-After` is more than a
minute away (a shorter one is a [rate limit](/steward/apis/allowances/rate-limits/)'s). An API that says it differently names it:

<div class="tabs-begin"></div>

#### In application.yaml

<div class="code-tabs-begin"></div>

```yaml
steward:
  allowances:
    scores-api:
      used-up-status: 401        # an API that answers 401
      used-up-retry-after: 0s    # whatever its Retry-After
```

##### Options

| In `application.yaml` | What it sets | Required | Default |
|---|---|---|---|
| `used-up-status`, `used-up-retry-after` | which responses mean the API refused a call as used up (such as `401`, `0s`: any `Retry-After`) | no | 429, over 60s |

<div class="code-tabs-end"></div>

#### In A Class

<div class="code-tabs-begin"></div>

```java
public boolean usedUp(int status, Long retryAfterSeconds) { return status == 401; }   // an API that answers 401
```

##### Options

| In a class | What it sets | Required | Default |
|---|---|---|---|
| `usedUp(status, retryAfter)` | which responses mean the API refused a call as used up (such as `401`, `0s`: any `Retry-After`) | no | 429, over 60s |

<div class="code-tabs-end"></div>

<div class="tabs-end"></div>

### A Jump In The Count

When the API's count falls well beyond what Steward counted since its last response (more than 10, or 5% of the
limit), Steward warns and logs it:

```
The API's count fell 100 more than our 1 call since its last response: is another app using this key?
```

The usual cause is the same key in another program: a laptop and a server, a test script, a colleague. Give each its
own key if the API allows.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/reference/">&larr; Reference</a>
<a href="/steward/reference/annotations/">Annotations &rarr;</a>
</nav>
