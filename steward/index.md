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

**Start:** [Install](/steward/install/) · [Set up](/steward/set-up/)<br>
**Guide:** [Using Steward](/steward/using-steward/) · [How calls are counted](/steward/how-calls-are-counted/) ·
[Rate limits](/steward/rate-limits/) · [Storage](/steward/storage/) · [Monitoring](/steward/monitoring/) · [Testing](/steward/testing/)<br>
**Reference:** [Configuration](/steward/configuration/) · [Warnings](/steward/warnings/) · [Limitations](/steward/limitations/) ·
[Example projects](/steward/example-projects/)

### What it is

Steward is a lightweight Java library that keeps your usage limits for the work that matters most. A limit doesn't
know which of your work matters: once it runs out, an API refuses whatever call comes next, or keeps going and bills
you. When a limit runs low, Steward lets only important work go ahead (a page someone is waiting for, not a
background backfill). And before work starts, it estimates what it will cost and tells you whether it fits.

For example:

- **API calls:** free tiers can be very restrictive, such as 1,000 calls a day.
- **Database reads:** free plans limit reads or writes a month.
- **AI tokens:** a monthly allowance, or a spending cap you set yourself.
- **Billed APIs and services:** a free allowance, then billed per use (Google Maps Platform, for one). Stop before
  the bill starts, or at a budget you choose.

### What it isn't

- **Not a limit on calls coming in to your server.** Protecting your own API from too many requests is a gateway's
  job (Spring Cloud Gateway's request rate limiter, for one).
- **Not a speed limit.** To cap how fast your code calls something (so many a second or a minute), use a rate
  limiter such as [Bucket4j](https://github.com/bucket4j/bucket4j). Steward is for what's left over a day or a
  month (it keeps an API's speed limit too, if it has one: [Rate limits](/steward/rate-limits/)).
- **One app, one count.** It doesn't share one allowance between several copies of your app on different machines.

Known gaps in what it does: [Limitations](/steward/limitations/).

### How it works

**On every call, by itself.** A call is one request to the API.

| When | Steward |
|---|---|
| Before it's sent | checks there's enough left at its priority; if not, refuses it and says why |
| After the answer | takes the API's own count from it |
| When the limit runs low | stops less important work first: **optional** work at 30% left (configurable), **normal** work at the reserve; **essential** work may spend everything |

**For your app's jobs, when you ask.** A job is work made of several calls: fetching fixtures, following a match.

| When | Steward |
|---|---|
| Before it starts | estimates its cost and whether it fits ("about 132 calls, 6 more fit today"), or adds several up ("309 calls · fits · 593 to spare") |
| Before costly work | says whether to ask the person first, and offers what fits if the whole job won't |
| Before optional work | says whether it's worth the calls now, so your app can fetch on its own (on page load, in a job) instead of behind a button |
| After it runs | learns what it really cost, so the next estimate is closer |

At any time, it shows what's spent, what's left and when it starts again.

One call, from your code to the API and back:

```mermaid
sequenceDiagram
    participant App as Your code
    participant S as Steward
    participant API as The API
    App->>S: a call (essential)
    S->>S: enough left at this priority?
    alt yes
        S->>API: the request
        API-->>S: the answer + X-RateLimit-Remaining: 587
        S->>S: keep 587 (the API's own count)
        S-->>App: the answer
    else no
        S-->>App: Steward.Refused: "1 calls needed, 0 left until it resets"
    end
```

The examples use one made-up football API, introduced in [Set up](/steward/set-up/).
{% endraw %}
