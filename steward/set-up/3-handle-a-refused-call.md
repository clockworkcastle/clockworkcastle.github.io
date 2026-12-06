---
title: '3. Handle a refused call'
permalink: /steward/set-up/3-handle-a-refused-call/
nav_order: 3
parent: 'Set up'
grand_parent: 'Steward'
---

# 3. Handle a refused call

{% raw %}
A refused call throws `Steward.Refused` (an `IllegalStateException`) where your code made it, before anything is
sent. Its message says why, and `retryAfter()` says when it could go (the reset, or the next free slot):

```
1 call needed, 0 left (50 kept spare) until it resets
```

- **In a web request** – nothing to write. Steward answers `503 Service Unavailable`, with the reason as a Problem
  Detail (RFC 9457) and a `Retry-After`, so the page can show it. A handler of your own for `Steward.Refused` (or
  `IllegalStateException`) wins.
- **In a background job** – catch it, and log it or try again after `retryAfter()`.

```
HTTP/1.1 503 Service Unavailable
Retry-After: 3600
Content-Type: application/problem+json

{"type": "about:blank", "title": "Service Unavailable", "status": 503, "detail": "1 call needed, 0 left (50 kept spare) until it resets"}
```
{% endraw %}
