# nuxt-amplify-skills

## Objetivo

`nuxt-amplify-skills` reúne skills para integrar AWS Amplify Gen 2 com Nuxt SSR universal e Nitro, com foco em contexto por requisição, cookies, Auth/Data e segurança.

Este pacote não é uma aplicação final. Ele é uma coleção portátil de instruções para agentes de código trabalharem em projetos reais com padrões consistentes.

## Compatibilidade

| Agente | Entrada recomendada |
| --- | --- |
| Cursor | `.cursor/rules/skills.mdc` e aliases em `.cursor/skills/<skill-name>` |
| Codex | `skills/<skill-name>/SKILL.md` ou cópia/symlink em `$CODEX_HOME/skills` |
| Claude Code | `CLAUDE.md`, depois `skills/<skill-name>/SKILL.md` |
| GitHub Copilot | `.github/copilot-instructions.md`, apontando para `AGENTS.md` e `skills/` |

## Estrutura

- `AGENTS.md`: instruções operacionais para agentes.
- `CLAUDE.md`: ponto de entrada curto para Claude Code.
- `.cursor/rules/skills.mdc`: regra de descoberta para Cursor.
- `.cursor/skills/<skill-name>`: symlink para `skills/<skill-name>`.
- `.github/copilot-instructions.md`: instruções curtas para GitHub Copilot.
- `skills/<skill-name>/SKILL.md`: fonte canônica da skill.
- `skills/<skill-name>/reference.md`: detalhes carregados somente quando a skill pedir.

## Stack Coberta

- AWS Amplify Gen 2
- Nuxt
- Nitro
- Cognito
- AppSync Data
- TypeScript

## Como Escolher Skills

1. Leia `AGENTS.md` para as regras gerais da coleção.
2. Escolha a menor skill que cobre a tarefa.
3. Use `amplify-nuxt-ssr-plugins` como baseline quando a tarefa cruzar vários temas.
4. Leia `reference.md` apenas quando a skill ou a complexidade da tarefa pedir.
5. Valide com os comandos disponíveis no projeto alvo.

## Skills Disponíveis

| Skill | Quando usar |
| --- | --- |
| `amplify-nuxt-nitro-server` | Integra AWS Amplify Gen 2 em rotas e middleware Nitro (server/api, server/middleware) com contexto isolado por pedido: runWithAmplifyServerContext, cookies via H3Event, utilitário runAmplifyApi. Usar ao implementar server/api que chamam Auth/Data, proteger endpoints com sessão Cognito, ou quando plugins Nuxt não aplicam ao diretório server/. |
| `amplify-nuxt-ssr-plugins` | Configura plugins Nuxt (.client/.server) para AWS Amplify Gen 2 com SSR: Amplify.configure(amplify_outputs), generateClient tipado, runWithAmplifyServerContext, cookies Cognito via useCookie e provide em useNuxtApp. Usar ao criar ou corrigir integração Amplify em Nuxt 3/4, erros "Library not configured", Data/Auth em useAsyncData, ou antes de tocar em server/api sem utilitário Nitro. |

## Qualidade e Validação

Execute o menor conjunto relevante que existir no projeto alvo:

- `npm run build`
- `npm run typecheck`
- `npm test`
- `npx ampx sandbox`
- `manual SSR session test`

## Notas de Uso

- Trate Amplify Gen 2 como padrão; não misture fluxo Gen 1 salvo projeto legado.
- Use amplify-nuxt-nitro-server para server/api e server/middleware.
- Nunca reutilize estado derivado de cookies entre requisições Nitro.

## Instalação por Symlink

Para Codex:

```bash
mkdir -p "$HOME/.codex/skills"
for d in skills/*; do
  name="$(basename "$d")"
  ln -sfn "$(pwd)/$d" "$HOME/.codex/skills/$name"
done
```

Para Claude Code:

```bash
mkdir -p "$HOME/.claude/skills"
for d in skills/*; do
  name="$(basename "$d")"
  ln -sfn "$(pwd)/$d" "$HOME/.claude/skills/$name"
done
```

Para Cursor em um projeto consumidor:

```bash
mkdir -p .cursor/skills
for d in skills/*; do
  name="$(basename "$d")"
  ln -sfn "../../skills/$name" ".cursor/skills/$name"
done
```

## Prompt Base

```text
Siga AGENTS.md, escolha a menor skill aplicável em skills/<nome>/SKILL.md e carregue reference.md somente se necessário.

Contexto:
- Stack: AWS Amplify Gen 2, Nuxt, Nitro, Cognito, AppSync Data, TypeScript
- Objetivo: <descreva a tarefa>
- Restrições: <auth, dados, UX, performance, compatibilidade>
- Validação esperada: <testes/build/lint>
```
