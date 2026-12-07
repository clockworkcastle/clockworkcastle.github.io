---
title: 'Confirmation'
permalink: /steward/usage/confirmation/
nav_order: 3
parent: 'Usage'
grand_parent: 'Steward'
---

# Confirmation

{% raw %}
Before costly work a person starts (a button, a page), whether to check with them first, like a "This will use about
132 calls: go ahead?" dialog, and something smaller if the whole job won't fit. Steward says whether to ask, why, and
the choices (`steward.offer(...)`); showing them is your app's job.

```java
Offer offer = steward.offer(LIVE_MATCH, refreshes, settings);
offer.ask();       // true
offer.why();       // "about 132 calls is 15% of the 902 remaining"
offer.choices();   // "about 132 calls · 902 remaining"
                   // "Not now: starts again at 00:00 UTC"
```

It asks when:

- **It doesn't fit** – at the work's priority.
- **It crosses a line** – it would spend the reserve, or take what's remaining below where optional work stops.
- **It costs a lot** – more than 10% of what's remaining (`askAbove()`; 0 asks every time).

Otherwise `ask()` is false, and the one choice is all of it. The choices:

- **`ALL`** – when it fits: "about 132 calls · 902 remaining".
- **`WHAT_FITS`** – when an "up to" or step-by-step action doesn't fit whole: "20 of the 40 · 20 calls". For a plan,
  its parts in order (optional ones last), cutting down the one that can be: "902 calls · squads 302 of the 500".
- **`IMPORTANT_ONLY`** – when a plan doesn't fit, but does without its optional work (`plan.offer()`): "Only the
  important parts: 137 calls".
- **`NOT_NOW`** – always: "Not now: starts again at 00:00 UTC".

Each choice has its `units()` (or a plan's `items()`) to run. An offer holds nothing: whatever the person picks is
checked again when it runs, so if other work spent the calls meanwhile, the run is refused with its reason.

In a web app, that's two requests: one for the offer, one to run the choice.

```java
@GetMapping("/api/matches/{id}/follow/offer")       // the pop-up: why, and the choices
Offer offer(@PathVariable long id) {
    return steward.offer(LIVE_MATCH, refreshes, settings);
}

@PostMapping("/api/matches/{id}/follow")            // the person chose: run it
Match follow(@PathVariable long id, @RequestParam long units) {
    return steward.run(LIVE_MATCH, units, settings, () -> followMatch(id, units)).result();
}
```

### Options

| In `application.yaml` | In a class | What it sets | Required | Default |
|---|---|---|---|---|
| `ask-above` | `askAbove()` | ask the person before work costing more than this share of what's remaining; 0: every time | no | 0.1 (10%) |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/balance/">&larr; Balance</a>
<a href="/steward/usage/estimates/">Estimates &rarr;</a>
</nav>
