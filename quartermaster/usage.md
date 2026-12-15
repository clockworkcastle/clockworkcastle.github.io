---
title: 'Usage'
permalink: /quartermaster/usage/
nav_order: 3
parent: 'Quartermaster'
has_children: true
has_toc: false
---

# Usage

{% raw %}
An app adds its own pieces to the template as Spring beans, never by copying or editing the template's code:

1. **[Your App's Pieces](/quartermaster/usage/app-pieces/)** – the beans an app adds: pages in the top bar, settings, API keys,
   setup checks.
2. **[Pages And The Kit](/quartermaster/usage/pages-and-the-kit/)** – the page head and top bar, slots, the JavaScript kit, themes,
   wording.
3. **[REST API](/quartermaster/usage/rest-api/)** – the template's endpoints, the one response format, and standard errors.
4. **[API Allowances](/quartermaster/usage/api-allowances/)** – what an app's outside APIs may spend, with Steward.

A page of its own, in the top bar:

```java
@Controller
public class NotesController {
    @GetMapping("/notes")
    public String notes() {
        return "notes/notes";                                        // templates/notes/notes.html
    }

    @Bean
    static NavItem notesNav() {
        return new NavItem("Notes", "/notes", 10);                   // in the top bar
    }
}
```

<div class="code-source">Example: <a href="/quartermaster/#example">Notes</a></div>

```html
<!DOCTYPE html>
<html xmlns:th="http://www.thymeleaf.org">
<head th:replace="~{core/fragments :: pageHead}"></head>
<body>
<nav th:replace="~{core/fragments :: navbar}"></nav>
<main class="container py-4">...</main>
</body>
</html>
```

<div class="code-source">Example: <a href="/quartermaster/#example">Notes</a></div>

Its tables, as a Flyway file (`src/main/resources/db/migration/V1__tables.sql`):

```sql
CREATE TABLE notes (id INTEGER PRIMARY KEY, title TEXT NOT NULL, body TEXT, saved_at TEXT NOT NULL);
```

<div class="code-source">Example: <a href="/quartermaster/#example">Notes</a></div>

Its SQL, in a repository:

```java
@Repository
public class NoteRepository {
    private final JdbcClient db;

    public NoteRepository(JdbcClient db) { this.db = db; }

    public List<Note> all() {
        return db.sql("SELECT id, title, body FROM notes ORDER BY saved_at DESC").query(Note.class).list();
    }
}
```

<div class="code-source">Example: <a href="/quartermaster/#example">Notes</a></div>

Until the app is set up (a storage place chosen, every API key saved, and each `ReadyCheck` passing), its pages go to
Setup.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/quartermaster/configuration/storage/">&larr; Storage</a>
<a href="/quartermaster/usage/app-pieces/">Your App's Pieces &rarr;</a>
</nav>
