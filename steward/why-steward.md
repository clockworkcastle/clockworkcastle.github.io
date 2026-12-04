---
title: 'Why Steward'
permalink: /steward/why-steward/
nav_order: 1
parent: 'Steward'
---

# Why Steward

{% raw %}
### What it is

Steward is a lightweight Java library that manages your resource quotas. It decides how each quota is spent, so the
work that matters most always has some left. It also tells you what work will cost before you run it, and when
there's enough to spare to fetch on its own.

For example:

- **API calls:** free tiers can be very restrictive, such as 1,000 calls a day.
- **Database reads:** a free plan's limit on reads or writes a month.
- **AI tokens:** a monthly allowance, or a spending cap you set yourself.
- **Pay-as-you-go services:** a free allowance, then billed per use. Stop before the bill starts, or at a budget you
  choose.

*Why the name?* In a castle, the steward kept the provisions and decided how they were shared out.

#### The problem

An API with a limited allowance doesn't know which of your calls matter. It answers every call until the allowance
runs out, then refuses the next one, whatever it is. So a call that could have waited can use up what an important
one needed later. And you only find out what a job cost after it has run.

### What Steward does

| When | Steward |
|---|---|
| Before a call | checks there's enough left at the call's priority; if not, refuses it and says why (nothing is sent) |
| Running low | keeps calls back for essential work; optional work stops first |
| After a call | takes the API's own count from its answer |
| Before a job | estimates it before anything is sent: "about 132 calls, 6 more fit today" |
| Before a day's work | adds the jobs up: "309 calls · fits · 593 to spare" |
| After a job | learns what it really cost, so the next estimate is closer |
| Before optional work | says whether it's worth the calls now, so your app can fetch on its own (on page load, in a job) instead of behind a button |
| Any time | shows what's spent, what's left and when it starts again |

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

### What it isn't

- **Not a limit on calls coming in to your server.** Protecting your own API from too many requests is a gateway's
  job (Spring Cloud Gateway's request rate limiter, for one).
- **Not a speed limit.** To cap how fast your code calls something (so many a second or a minute), use a rate
  limiter such as [Bucket4j](https://github.com/bucket4j/bucket4j). Steward is for what's left over a day or a
  month (it keeps an API's speed limit too, if it has one: [Rate limits](/steward/rate-limits/)).
- **One app, one count.** It doesn't share one allowance between several copies of your app on different machines.
{% endraw %}
