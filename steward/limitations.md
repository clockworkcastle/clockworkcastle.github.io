---
title: 'Limitations'
permalink: /steward/limitations/
nav_order: 10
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

And by design, it doesn't share one allowance between several machines, or protect your own server from callers.
{% endraw %}
