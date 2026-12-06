---
title: 'Set up'
permalink: /steward/set-up/
nav_order: 2
parent: 'Steward'
has_children: true
---

# Set up

{% raw %}
Four steps, using the football app from [Example](/steward/#example):

1. **[Create Steward](/steward/set-up/create-steward/)** – done for you in Spring Boot; a few lines anywhere else.
2. **[Declare an allowance](/steward/set-up/declare-an-allowance/)** – tell Steward about the API's limit.
3. **[Connect your HTTP client](/steward/set-up/connect-your-http-client/)** – every call is then checked and counted.
4. **[Handle a refused call](/steward/set-up/handle-a-refused-call/)** – what your app does when there isn't enough left.

For anything that isn't a `RestClient` (another client, a database, an AI model), see [Other clients](/steward/set-up/other-clients/).
Every option is in [Configuration](/steward/reference/configuration/).
{% endraw %}
