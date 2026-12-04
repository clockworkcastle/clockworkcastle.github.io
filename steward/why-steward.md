---
title: 'Why Steward'
permalink: /steward/why-steward/
nav_order: 1
parent: 'Steward'
---

# Why Steward

{% raw %}
### What it is

Steward is a lightweight Java library for a quota **someone else controls**: an API's free tier, a hosted
database's reads, an AI model's tokens. It decides how your allowance is spent, so the work that matters most always
has some left.

### The problem

An API with a limited allowance doesn't know which of your calls matter. It answers every call until the allowance
runs out, then refuses the next one, whatever it is. So a call that could have waited can use up what an important
one needed later. And you only find out what a job cost after it has run.

### What Steward does

| When | Steward |
|---|---|
| Before a call | checks there's enough left at the call's priority; if not, refuses it and says why (nothing is sent) |
| Running low | keeps calls back for essential work; optional work stops first |
| After a call | takes the API's own count from its answer |
| Before a job | estimates it: "about 132 calls, 6 more fit today" |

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
- **Not for limits you set yourself.** To cap how fast your own code may call something, use a rate limiter such as
  [Bucket4j](https://github.com/bucket4j/bucket4j).
- **One app, one count.** It doesn't share one allowance between several copies of your app on different machines.

*Why the name?* In a castle, the steward kept the provisions and decided how they were shared out.
{% endraw %}
