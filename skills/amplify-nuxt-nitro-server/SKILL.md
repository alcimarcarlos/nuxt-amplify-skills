---
name: amplify-nuxt-nitro-server
description: Nitro server behavior for Nuxt apps hosted on AWS Amplify, including env, cookies, and BFF routes. Use when changing Amplify-hosted server routes or middleware.
---

# Amplify + Nitro

1. Detect hosting-only Amplify (`@aws-amplifygen3/adapter-nuxt`) versus Gen 2 Auth/Data.
2. Read `server/` middleware before changing proxy or cookie behavior.
3. Hosting-only apps: keep API calls on the BFF, forward only needed headers, and validate origin on mutations.
4. Gen 2 apps: derive Amplify server context from the current `H3Event` cookies. Never reuse that context across requests.
5. Fail closed when required env vars are missing (`NUXT_PUBLIC_API_ORIGIN`, session secrets, simulator pass).

Read `reference.md` only for Gen 2 server helpers.
