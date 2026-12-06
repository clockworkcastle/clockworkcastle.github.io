---
title: 'Limitations'
permalink: /steward/reference/limitations/
nav_order: 2
parent: 'Reference'
grand_parent: 'Steward'
---

# Limitations

{% raw %}
Where Steward falls short, and what to do about it:

- **Reactive and streaming calls** – `spend` counts when a call returns, so a reactive `WebClient` (whose `Mono`
  returns before anything is sent) needs `.block()` inside `spend`, and a streamed AI response's tokens arrive only
  in its last chunk: pass them on yourself with `steward.said(...)`, or don't stream. There's no reactive
  interceptor yet.
- **Used up, then upgraded** – if the free allowance runs out and you then buy a bigger plan, Steward has 0 left and
  sends nothing, so no response comes back with the new numbers. It catches up when the period resets, or sooner if the
  API has a usage check (asked again once its number is 15 minutes old).
- **An API that never says its limit** – in its headers or a usage check. Then the limit you declare is all Steward
  knows. Don't hard-code it: put it in `application.yaml` (`steward.allowances.<name>.limit`) or let your app's
  settings change it, so a user who upgrades can say so.
- **Several apps on one key** – each keeps its own count. With usage headers they stay close to the API's count,
  since every response brings it; without them, each only counts its own calls. Priorities apply within one app, not
  across them. Give each app its own key where the API allows.
- **Spring Boot gets the most** – in other Java apps, allowances are declared in code, a client other than Java's
  `HttpClient` is wrapped call by call (`spend`), and there's no Actuator endpoint
  ([As A Plain Java Class](/steward/set-up/allowances/#as-a-plain-java-class)).

For what Steward deliberately doesn't do, see [What It Isn't](/steward/#what-it-isnt).
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/reference/warnings/">&larr; Warnings</a>
<a href="/steward/reference/example-projects/">Example Projects &rarr;</a>
</nav>
