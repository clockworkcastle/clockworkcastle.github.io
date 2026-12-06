---
title: 'Install'
permalink: /steward/install/
nav_order: 1
parent: 'Steward'
---

# Install

{% raw %}
Steward is one jar, and needs only Java 25.

### From Maven Central

Not yet: Steward isn't on Maven Central. Once it is, this will be all you need:

```xml
<dependency>
  <groupId>io.github.clockworkcastle</groupId>
  <artifactId>steward</artifactId>
  <version>0.6.0</version>
</dependency>
```

### From source

1. **Clone** – this repo, and check out the `v0.6.0` tag.
2. **Build** – into your local Maven repository:

   ```
   mvn install
   ```

3. **Add** – it to your app, as above.

Then [set it up](/steward/set-up/): next, declare an [allowance](/steward/set-up/allowances/) for each API.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/">&larr; Steward</a>
<a href="/steward/set-up/">Set up &rarr;</a>
</nav>
