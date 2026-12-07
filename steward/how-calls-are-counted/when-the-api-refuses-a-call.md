---
title: 'When The API Refuses A Call'
permalink: /steward/how-calls-are-counted/when-the-api-refuses-a-call/
nav_order: 4
parent: 'How Calls Are Counted'
grand_parent: 'Steward'
---

# When The API Refuses A Call

{% raw %}
Sometimes Steward thinks there's room and the API says no: another app used the rest, or the count drifted. Steward
doesn't count the refused call, and puts its count right straight away:

1. **From the refusal's usage headers** – if it has them.
2. **Else from the usage check** – if there is one.
3. **Else by sending nothing** – until the refusal's `Retry-After`, or the reset.

Which responses mean "used up" is the allowance's to say. By default it's a `429` whose `Retry-After` is more than a
minute away (a shorter one is a [rate limit](/steward/rate-limits/)'s). An API that says it differently names it:

```java
public boolean usedUp(int status, Long retryAfterSeconds) { return status == 401; }   // an API that answers 401
```

### Options

| In `application.yaml` | In a class | What it sets | Required | Default |
|---|---|---|---|---|
| `used-up-status`, `used-up-retry-after` | `usedUp(status, retryAfter)` | which responses mean the API refused a call as used up (such as `401`, `0s`: any `Retry-After`) | no | 429, over 60s |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/how-calls-are-counted/when-the-count-can-drift/">&larr; When The Count Can Drift</a>
<a href="/steward/how-calls-are-counted/a-jump-in-the-count/">A Jump In The Count &rarr;</a>
</nav>
