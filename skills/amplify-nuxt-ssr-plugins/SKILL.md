---
name: amplify-nuxt-ssr-plugins
description: Nuxt on AWS Amplify Hosting, including the Gen 3 Nitro adapter and optional Amplify Auth/Data plugins. Use when changing Amplify deploys, Nuxt SSR plugins, or Amplify client setup.
---

# Amplify + Nuxt

Detect which Amplify mode the app actually uses.

## Mode A — Amplify Hosting (current Evenyx)

`produtor-www` uses `@aws-amplifygen3/adapter-nuxt` and `amplify.yml`. It does **not** use Cognito or `amplify_outputs.json`.

1. Keep `nitro.preset` on `@aws-amplifygen3/adapter-nuxt/nitro.config` unless the task is a hosting migration.
2. Build with the repo scripts (`npm run build`). Amplify artifacts come from `.output`.
3. Put secrets in Amplify environment variables and private `runtimeConfig`.
4. Preserve BFF same-origin checks behind CloudFront. Allow the public host, not only the internal Amplify host.
5. Do not add `aws-amplify` Auth/Data plugins to a hosting-only app.

## Mode B — Amplify Gen 2 Auth/Data

Use this only when `amplify_outputs.json` or `aws-amplify` is already in the app.

1. Configure Amplify once in plugins. Use server entry points (`aws-amplify/auth/server`, `data/server`) on SSR.
2. Wrap server calls in `runWithAmplifyServerContext`. Build cookie storage per request.
3. Do not import browser Amplify APIs inside `server/`.
4. Never log Cognito cookies or tokens.

Read `reference.md` only for Gen 2 plugin details.
