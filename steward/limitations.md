---
title: 'Limitations'
permalink: /steward/limitations/
nav_order: 11
parent: 'Steward'
---

# Limitations

{% raw %}
**Steward only knows what the API tells it.** Two cases where that's not enough:

- **Used up, then upgraded.** If the free allowance runs out and you then buy a bigger plan, Steward has 0 left and
  sends nothing, so no answer comes back with the new numbers. It catches up when the period resets, or sooner if
  the API has a usage check (`usage()`, asked again once its number is 15 minutes old).
- **An API that never says its limit**, in its headers or a usage check. Then the limit you declare is all Steward
  knows. Don't hard-code it: put it in `application.yaml` (`steward.allowances.<name>.limit`) or let your app's
  settings change it, so a user who upgrades can say so.

**Spring Boot gets the most.** In other Java apps, Steward does the same counting and deciding, but allowances are
declared in code, a client other than Java's `HttpClient` is wrapped call by call (`spend`), and there are no metrics
or Actuator endpoint ([Without Spring](/steward/set-up/#without-spring)).

**Several apps on one key.** Each keeps its own count. If the API sends usage headers, they stay close to its count,
since every answer brings it; if not, each only counts its own calls. Priorities apply within one app, not across
them. Give each app its own key where the API allows.

For what Steward deliberately doesn't do, see [What it isn't](/steward/#what-it-isnt).
{% endraw %}
