---
title: 'Install'
permalink: /steward/install/
nav_order: 1
parent: 'Steward'
---

# Install

{% raw %}
Steward is one jar, and needs only Java 25. It isn't on Maven Central yet:

1. **Clone** – this repo, and check out the `v0.5.0` tag.
2. **Build** – into your local Maven repository:

   ```
   mvn install
   ```

3. **Add** – it to your app:

   ```xml
   <dependency>
     <groupId>io.github.clockworkcastle</groupId>
     <artifactId>steward</artifactId>
     <version>0.5.0</version>
   </dependency>
   ```

Then:

- **Spring Boot 4** – you have a `Steward` bean, set up for you.
- **Any other Java app** (plain Java, Dropwizard, Quarkus) – create it in a few lines: [Without Spring](/steward/set-up/#without-spring).
  Steward's Spring dependencies are optional, so you get none of them.
- **[Quartermaster](https://github.com/clockworkcastle/quartermaster)** – Steward is already included.
{% endraw %}
