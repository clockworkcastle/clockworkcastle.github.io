---
title: 'Pooled Allowances'
permalink: /steward/usage/pooled-allowances/
nav_order: 12
parent: 'Usage'
grand_parent: 'Steward'
---

# Pooled Allowances

{% raw %}
When one paid key serves everyone (a hosted app), mark its allowance pooled, give each person a ceiling if you want
one, and run each person's work as theirs. Work outside `as` (scheduled fetches, data everyone reads) is the pool's.

<div class="tabs-begin"></div>

### In application.yaml

```yaml
steward:
  allowances:
    scores-api:
      limit: 100000
      period: month
      mode: pooled             # default: individual (one person's or one app's own key)
      per-user-limit: 50       # optional: each person's ceiling...
      per-user-period: day     # ...a day
```

### In A Class

```java
public long limit()      { return 100_000; }
public Period period()   { return Period.MONTH; }
public Mode mode()       { return Mode.POOLED; }                  // default: INDIVIDUAL (one person's or app's own key)
public PerUser perUser() { return new PerUser(50, Period.DAY); }  // optional: each person's ceiling, a day
```

<div class="tabs-end"></div>

Then run each person's work as theirs:

```java
Steward.as("user-42", () -> scores.refresh(league));   // counts towards the pool and user-42

Steward.Share s = steward.share("scores-api", "user-42");
s.left();        // 10 (of their 50 today)
s.available();   // 6: the pool can only give 6 now, so that's what they can do
```

- **A ceiling, not a ration** – a person can never use more than the pool can give: what's available inside `as` (and
  so every check, offer, What Fits and breakdown) is the smaller of what's left of their limit and what the pool can
  give.
- **Refusals say which** – "Your share: 50 of 50 calls used today, resets 00:00 UTC", or the pool's usual line.
- **Signed-in users** – in a Spring web app, `steward.pooled.user-from-principal: true` runs each request as its
  signed-in user (the principal's name). Pass an id, never personal data: it's kept in `steward_share`.
- **Only need "N a day each"?** That's a table and a check; you may not need Steward for it. Pooled allowances earn
  their place for keeping the pool in step with the API, priorities across people, and every answer being per person.

Work that mustn't stop half way can hold its likely cost while it runs, so other work can't take it:

```java
static final Action GAME = Action.of("odds-api", "followed game", Cost.each(1)).stepByStep().reserved();

steward.run(GAME, windows, settings, () -> follow(match));   // holds its likely cost; what's unspent is released at the end
```
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/usage-level/">&larr; Usage Level</a>
<a href="/steward/how-calls-are-counted/">How Calls Are Counted &rarr;</a>
</nav>
