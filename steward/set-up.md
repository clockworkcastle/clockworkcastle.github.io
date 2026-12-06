---
title: 'Set up'
permalink: /steward/set-up/
nav_order: 2
parent: 'Steward'
has_children: true
---

# Set up

{% raw %}
Three steps, using the football app from [Example](/steward/#example). In a Spring Boot app, adding the jar gives you a
`Steward` bean (with its tables made in your database, or kept in memory if there isn't one): ask for it in a
constructor, like any other bean.

1. **[Declare an allowance](/steward/set-up/declare-an-allowance/)** – tell Steward about the API's limit.
2. **[Connect your HTTP client](/steward/set-up/connect-your-http-client/)** – every call is then checked and counted.
3. **[Handle a refused call](/steward/set-up/handle-a-refused-call/)** – what your app does when there isn't enough left.

For anything that isn't a `RestClient` (another client, a database, an AI model), see [Other clients](/steward/set-up/other-clients/).
Not using Spring? See [Without Spring](/steward/set-up/without-spring/). Every option is in [Configuration](/steward/reference/configuration/).
{% endraw %}
