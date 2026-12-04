---
title: 'Declare an allowance'
permalink: /steward/declare-an-allowance/
nav_order: 2
parent: 'Steward'
---

# Declare an allowance

{% raw %}
One bean per API:

```java
@Component
class TrainsAllowance implements Allowance {
    public String resource() { return "trains-api"; }
    public String label()    { return "Example Trains API"; }
    public long limit()      { return 1000; }                  // a day
    public Period period()   { return Period.DAY; }            // starts again at midnight UTC
    public long reserve()    { return 50; }                    // only essential work may spend these
    public Headers headers() { return Headers.X_RATELIMIT; }   // where its answers say what's left
}
```

Where APIs say what's left:

| Declare | The API sends |
|---|---|
| `Headers.X_RATELIMIT` | `X-RateLimit-Remaining`, `-Limit`, `-Reset` |
| `Headers.IETF_STRUCTURED` | `RateLimit: "default";r=15;t=23` (the IETF's current draft) |
| `Headers.IETF` | `RateLimit-Remaining`, `-Limit`, `-Reset` (earlier drafts) |
| `Headers.left("x-calls-left").withCost("x-call-cost")` | its own names |
| `Headers.NONE` (default) | nothing: Steward counts each call |

Name the headers for the **day's or month's** allowance, not a per-minute limit's.
{% endraw %}
