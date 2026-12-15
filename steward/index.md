---
title: 'Steward'
permalink: /steward/
nav_order: 2
has_children: true
has_toc: false
---

<img src="/assets/logos/steward-wordmark.svg" alt="Steward" height="96">

[Steward on GitHub](https://github.com/clockworkcastle/steward){: .btn .btn-primary }

{% raw %}
*In a castle, the steward keeps the provisions and decides how they're shared out.* Steward is part of [Clockwork Castle](https://github.com/clockworkcastle).

**Start:** [Install](/steward/install/) · [Configuration](/steward/configuration/)<br>
**Guide:** [Usage](/steward/usage/) ([Spend](/steward/usage/spend/) · [Plan](/steward/usage/plan/) · [Fetch](/steward/usage/fetch/)) · [Troubleshooting](/steward/troubleshooting/) · [Monitoring](/steward/monitoring/) · [Testing](/steward/testing/)<br>
**More:** [Limitations](/steward/limitations/) · [Example Projects](/steward/example-projects/)

### Overview

#### What It Is

Steward is a lightweight Java library for managing the usage of strictly limited APIs. Describe an API's calls once,
and Steward knows every call your app can make: which are due, what they'll cost and whether they fit. It checks and
counts each one, and refetches your data only when it's due. Use it to:

- Stay within a free API tier, often restricted to a small number of requests a day or a month.
- Stop a billed API before you start paying, or before it gets too expensive.
- Keep a copy of an API's data fresh, in your own tables or cache, without spending calls you don't need to.

#### What It Isn't

Steward doesn't replace a gateway or a rate limiter. It won't:

- Protect your own API from too many requests. Use a gateway, such as
  [Spring Cloud Gateway](https://spring.io/projects/spring-cloud-gateway).
- Handle bursts or complex speed limits. Use a rate limiter, such as [Bucket4j](https://github.com/bucket4j/bucket4j).

### Features

- **[Endpoints](/steward/configuration/endpoints/)** – an API described once, as a Spring HTTP interface: every call known, estimates
  worked out, data refetched only when due.
- **[Plans](/steward/usage/plan/plans/)** – what work will cost before it runs, whether it fits and how many times.
- **[Confirmation](/steward/usage/plan/plans/#confirmation)** – whether to check with the person before costly work, and a smaller job if the
  whole won't fit.
- **[Priorities](/steward/usage/spend/priorities/)** – less important work stops first when a limit runs low.
- **[Balance](/steward/usage/spend/balance/)** – what's spent and remaining, in sync with the provider's own count.
- **[Calls](/steward/usage/plan/work/#calls)** – the calls behind a cost, which are due now, and in what order.
- **[Usage Level](/steward/usage/spend/balance/#usage-level)** – Low, Medium or High: how many runs of a piece of work the allowance covers.
- **[Pooled Allowances](/steward/usage/spend/pooled-allowances/)** – one key for everyone: who used what, a ceiling per person, and
  started work keeping what it needs.
- **[Actual Cost](/steward/usage/plan/actual-cost/)** – what calls and runs really cost, learnt from the API's own count.
- **[Spare Capacity](/steward/usage/spend/balance/#spare-capacity)** – background work uses what would otherwise go unused.

### Modes

An allowance is one of two modes, set with its `mode` option; everything else works the same in both:

- **Individual** (the default) – one account, with nobody's share counted: a person's own key, or a service's key
  that nobody else uses.
- **[Pooled](/steward/usage/spend/pooled-allowances/)** – one key shared by many people, each person's share counted and capped.

An app can mix them, one per allowance: a paid API's key shared by everyone (pooled), beside a free API's key that
only the app itself spends (individual).

### How It Works

On every call:

1. **Check** – is there enough remaining at the call's priority? It asks the [usage check](/steward/configuration/allowances/usage-check/) first if the resource's count is
   old, and refuses the call, saying why, if not.
2. **Wait** – for a free slot, if the resource also has a speed limit.
3. **Send** – the request, untouched.
4. **Count** – from the response: the resource's own count, or your estimated cost. A refused call isn't counted, and
   anything that doesn't add up becomes a warning.

When a limit runs low, less important work stops first: optional work at 30% remaining (configurable), then normal work at
the reserve. Essential work may spend everything.

One call, from your code to the API and back:

```mermaid
sequenceDiagram
    participant App as Your code
    participant S as Steward
    participant API as The API
    App->>S: a call (essential)
    S->>S: enough remaining at this priority?
    alt yes
        S->>API: the request
        API-->>S: the response + X-RateLimit-Remaining: 587
        S->>S: keep 587 (the API's own count)
        S-->>App: the response
    else no
        S-->>App: Steward.Refused: "1 call needed, 0 remaining until it resets"
    end
```

#### How Calls Are Counted

Steward keeps its count right on its own. Read this when the numbers look wrong, or before you rely
on an API that doesn't send usage headers.

##### Where "Remaining" Comes From

Steward takes what's remaining from the best source it has:

- **[Usage Headers](/steward/configuration/allowances/usage-headers/)** (the example sends them) – every response says what's remaining, and Steward keeps that number, whatever
  the API charged for the call. After each call, Steward's count is the API's.
- **No headers** – Steward counts each call itself, from your estimated cost and [`charges()`](/steward/configuration/allowances/which-responses-cost/). That's a guess at
  how the API counts, and it can [drift](/steward/#when-the-count-can-drift).
- **The [usage check](/steward/configuration/allowances/usage-check/)** (the example's `GET /usage`) – puts it right.

##### When The Count Can Drift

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

##### A Jump In The Count

When the API's count falls well beyond what Steward counted since its last response (more than 10, or 5% of the
limit), Steward warns and logs it:

```
The API's count fell 100 more than our 1 call since its last response: is another app using this key?
```

The usual cause is the same key in another program: a laptop and a server, a test script, a colleague. Give each its
own key if the API allows.

### Example

Every example in these docs is one app calling a made-up football scores API, with a limit of 1,000 calls a day.

| Endpoint | Gives | Costs |
|---|---|---|
| `GET /fixtures/{league}` | this week's fixtures | 1 call |
| `GET /results/{league}?page=` | last season's results, a page at a time | 1 call a page |
| `GET /teams/{id}/squad` | a team's players | 1 call |
| `GET /odds/{event}?markets=&regions=` | a fixture's odds | 1 call per market per region |
| `GET /matches/{id}/live` | a live match's score and minute | 1 call |
| `GET /matches/{id}/stats` | a live match's stats | 1 call |
| `GET /matches/{id}/events/{n}` | a goal, card or substitution's details | 1 call each |
| `GET /usage` | calls remaining today (read by the [allowance](/steward/configuration/allowances/usage-headers/#not-in-a-header), not the interface) | free |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<span></span>
<a href="/steward/install/">Install &rarr;</a>
</nav>
