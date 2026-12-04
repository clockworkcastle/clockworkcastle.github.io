---
title: 'Warnings'
permalink: /steward/warnings/
nav_order: 11
parent: 'Steward'
---

# Warnings

{% raw %}
In `steward.now(api).warnings()`. They never change what Steward allows.

| Warning | Usually means |
|---|---|
| "The API says its limit is 500; declared 1000." | the declared limit is wrong |
| "Possibly calls cost about 2 calls each lately, not 1 as declared." | the declared cost is wrong |
| "Possibly something else is using this key: …" | another program shares the key |
| "No usage headers read in the last 20 answers: …" | `headers()` names the wrong ones |
| "Possibly these headers are a rate limit's, not the allowance: …" | they're per-minute headers |
| "Not checked since the restart: …" | kept in memory, waiting for the API's count |
{% endraw %}
