---
title: 'Plans From Endpoints'
permalink: /steward/fetching/plans-from-endpoints/
nav_order: 5
parent: 'Fetching'
grand_parent: 'Steward'
---

# Plans From Endpoints

{% raw %}
`endpoints.calls(...)` is work a [plan](/steward/usage/plans/) takes: every call, the due ones counted.

```java
Plan refresh = steward.plan()
        .add(endpoints.calls(ScoresApi::fixtures))
        .add(endpoints.calls(ScoresApi::squad));

refresh.estimate().text();         // "16 calls · fits · 886 to spare"
refresh.all().estimate().text();   // "47 calls · fits · 855 to spare": from fresh, for a settings page
refresh.breakdown();               // each call, due or "fetched 2 h ago"
refresh.due();                     // the due calls, for code that makes them itself
refresh.run();                     // makes each due call, saved and noted; the after ones last

endpoints.calls(OddsApi::betWindow).forEach("event", followed).times(3);   // a call per game, 3 windows each
```

`run()` makes all of them or none, unless every endpoint is `@StepByStep`, which stops where the allowance can't take
the next call and says why.

Steward warns about calls through the group's client that aren't any of its interface's methods, and about a call
made again and again while it's fresh: "ScoresApi.fixtures(PL) called 12 times today while fresh: read it from where
it's saved".
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/fetching/reading/">&larr; Reading</a>
<a href="/steward/fetching/without-an-interface/">Without An Interface &rarr;</a>
</nav>
