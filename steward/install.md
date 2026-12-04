---
title: 'Install'
permalink: /steward/install/
nav_order: 2
parent: 'Steward'
---

# Install

{% raw %}
Steward is one jar. It needs Java 25 and Spring Boot 4 (or Spring 7 without Boot:
[Without Spring Boot](/steward/set-up/#without-spring-boot)), and keeps its count in two tables in your database, or in memory.

It isn't on Maven Central yet. Build it into your local Maven repository: clone this repo, check out the `v0.2.0`
tag, and run

```
mvn install
```

Then add it to your app:

```xml
<dependency>
  <groupId>io.github.clockworkcastle</groupId>
  <artifactId>steward</artifactId>
  <version>0.2.0</version>
</dependency>
```

In a Spring Boot app you then have a `Steward` bean. Using [Quartermaster](https://github.com/clockworkcastle/quartermaster)?
Steward is already included.
{% endraw %}
