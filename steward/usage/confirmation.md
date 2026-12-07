---
title: 'Confirmation'
permalink: /steward/usage/confirmation/
nav_order: 5
parent: 'Usage'
grand_parent: 'Steward'
---

# Confirmation

{% raw %}
Before costly work, whether it should be confirmed first, why, and the choices, including something smaller if the
whole job won't fit. Build the [plan](/steward/usage/plans/) as for an estimate, then read it with `confirmation()`:

```java
Offer offer = steward.plan()
        .add(LIVE_MATCH.every(Duration.ofSeconds(120)).over(Duration.ofHours(2)))
        .confirmation();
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
- **`WHAT_FITS`** – when an "up to" or step-by-step job doesn't fit whole: "20 of the 40 · 20 calls". For several jobs,
  their parts in order (optional ones last), cutting down the one that can be: "902 calls · squads 302 of the 500".
- **`IMPORTANT_ONLY`** – when several jobs don't fit, but do without their optional work: "Only the important parts:
  137 calls".
- **`NOT_NOW`** – always: "Not now: starts again at 00:00 UTC".

Each choice has its `units()` (or several jobs' `items()`) to run. Confirming holds nothing: whatever is picked is
checked again when it runs, so if other work spent the calls meanwhile, the run is refused with its reason.

In a web app, that's two requests: one for the choices, one to run the one picked.

```java
@GetMapping("/api/matches/{id}/follow/confirmation")   // the pop-up: why, and the choices
Offer confirmation(@PathVariable long id) {
    return steward.plan().add(LIVE_MATCH.every(Duration.ofSeconds(seconds)).over(Duration.ofHours(2))).confirmation();
}

@PostMapping("/api/matches/{id}/follow")               // the person chose: run it
Match follow(@PathVariable long id, @RequestParam long count) {
    return steward.run(LIVE_MATCH.times(count), () -> followMatch(id, count)).result();
}
```

### Options

| In `application.yaml` | In a class | What it sets | Required | Default |
|---|---|---|---|---|
| `ask-above` | `askAbove()` | ask the person before work costing more than this share of what's remaining; 0: every time | no | 0.1 (10%) |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/calls/">&larr; Calls</a>
<a href="/steward/usage/exception-handling/">Exception Handling &rarr;</a>
</nav>
