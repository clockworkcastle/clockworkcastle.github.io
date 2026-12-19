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
  <version>0.15.0</version>
</dependency>
```

### From Source

1. **Clone** – this repo, and check out the `v0.15.0` tag.
2. **Build** – into your local Maven repository:

   ```
   mvn install
   ```

3. **Add** – it to your app, as above.

---

What changed in each version: [CHANGELOG.md](https://github.com/clockworkcastle/steward/blob/main/CHANGELOG.md). What it must do: [openspec/specs](https://github.com/clockworkcastle/steward/blob/main/openspec/specs). Rules for
working on it: [CLAUDE.md](https://github.com/clockworkcastle/steward/blob/main/CLAUDE.md). MIT licence.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/">&larr; Steward</a>
<a href="/steward/configuration/">Configuration &rarr;</a>
</nav>
