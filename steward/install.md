---
title: 'Install'
permalink: /steward/install/
nav_order: 2
parent: 'Steward'
---

# Install

{% raw %}
```xml
<dependency>
  <groupId>io.github.clockworkcastle</groupId>
  <artifactId>steward</artifactId>
  <version>0.1.0</version>
</dependency>
```

In a Spring Boot app you then have a `Steward` bean. Using [Quartermaster](https://github.com/clockworkcastle/quartermaster)?
Steward is already included.

### Build from source

Not on Maven Central yet: clone this repo, check out the `v0.1.0` tag and build it into your local Maven repository:

```
mvn install
```
{% endraw %}
