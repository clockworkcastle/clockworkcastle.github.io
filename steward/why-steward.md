---
title: 'Why Steward'
permalink: /steward/why-steward/
nav_order: 1
parent: 'Steward'
---

# Why Steward

{% raw %}
### The problem

Your app uses an API with a free allowance, say 1,000 calls a day. The API answers calls in the order they come. So
a background job can use up the day, and then the call you actually needed fails.

For example: a job fetching last season's results uses up the day at 10am, and at 8pm the call that shows a live
score fails.

### What Steward does

Steward sits in your app, between your code and the API, and decides what the allowance is spent on:

- **Before each call**, it checks there's enough left. If not, it refuses the call and says why. Nothing is sent.
- **Important work goes first.** Some calls are kept spare for essential work, and optional work stops first.
- **After each call**, it reads what the API says is left. The API's count always wins.
- **Before you start something**, it estimates the cost: "about 132 calls, 6 more fit today".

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

It's small: one jar, Spring only, and two tables in your database (or none: it can keep its count in memory).

### What it isn't

It doesn't protect **your** server from too many requests (that's a gateway's job), and it doesn't share one
allowance between several machines.

It isn't a rate limiter either. [Bucket4j](https://github.com/bucket4j/bucket4j) limits how fast *you* let calls
through, by rules you set, and can share them across machines (Redis, a database): use it for that. Steward is a
lightweight library for a quota **someone else controls**: an API's free tier, a hosted database's reads, an AI
model's tokens. It takes the provider's own count, keeps some back for what matters, and tells you what's left and
what your next job will cost.

*Why the name?* In a castle, the steward kept the provisions and decided how they were shared out.
{% endraw %}
