---
title: 'Priorities'
permalink: /steward/usage/priorities/
nav_order: 7
parent: 'Usage'
grand_parent: 'Steward'
---

# Priorities

{% raw %}
Run work at a priority, and when a limit runs low the less important work stops first: the live score someone is
watching goes on, a backfill of last season's results waits.

```java
Steward.at(Priority.ESSENTIAL, () -> liveScore(matchId));    // GET /matches/{id}/live: may spend the 50 kept spare
Steward.at(Priority.OPTIONAL, () -> loadLastSeason("PL"));   // GET /results pages: stops once 30% is remaining
```

Every call made inside `Steward.at(...)`, however deep in your code, is checked at that priority. Calls outside it
are `NORMAL`.

- **`ESSENTIAL`** – goes while anything's remaining, the reserve too. The live score of the match being watched.
- **`NORMAL`** (default) – goes while more than the reserve is remaining. This week's fixtures.
- **`OPTIONAL`** – goes while more than 30% is remaining. Last season's results, as a one-off backfill.

With 1,000 a day, 50 kept spare and optional work stopping at 30%, each priority may spend down to its own line:

```mermaid
flowchart LR
    A["1,000 remaining"] -->|optional work stops at 300| B["300 remaining"]
    B -->|normal work stops at 50| C["50 remaining: the reserve"]
    C -->|only essential work| D["0 remaining"]
```

At 0 Steward stops, even for essential work. It doesn't send calls and wait for the API to refuse them, because some
APIs don't refuse past their free amount: they bill for it (Google Maps Platform, for one). The reserve and the 30%
are set per allowance: see Options, below.

### Options

| In `application.yaml` | In a class | What it sets | Required | Default |
|---|---|---|---|---|
| `optional-floor` | `optionalFloor()` | optional work stops below this share of the limit | no | 0.3 (30%) |
| `reserve` | `reserve()` | kept spare: only essential work may spend it | no | 0 |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/learnt-costs/">&larr; Learnt Costs</a>
<a href="/steward/usage/runs/">Runs &rarr;</a>
</nav>
