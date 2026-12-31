# Amplify + Nuxt Skills

Canonical skills live in `skills/<name>/SKILL.md`.

Detect the Amplify mode first:

- Hosting: `@aws-amplifygen3/adapter-nuxt`, `amplify.yml`, no Cognito. This is Evenyx `produtor-www`.
- Gen 2 Auth/Data: `amplify_outputs.json` or `aws-amplify` already present.

Do not add Gen 2 plugins to a hosting-only app. Read `reference.md` only for Gen 2 plugin details.

Validate with the app's `typecheck`, `test`, and `build` scripts.
