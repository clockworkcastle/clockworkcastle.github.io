---
title: 'Quick Start'
permalink: /quartermaster/quick-start/
nav_order: 1
parent: 'Quartermaster'
---

# Quick Start

{% raw %}
```
mvn spring-boot:run        # the template on its own: http://localhost:8600
mvn install                # put it in ~/.m2 for your apps
```

An app's whole `main`:

```java
@SpringBootApplication
public class NotesApplication {
    public static void main(String[] args) {
        LocalApp.run(NotesApplication.class, args);
    }
}
```
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/quartermaster/">&larr; Quartermaster</a>
<a href="/quartermaster/layout/">Layout &rarr;</a>
</nav>
