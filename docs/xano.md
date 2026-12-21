# Ligando as contas e o painel de ADM no Xano

O site já tem o código pronto. Falta criar o "back-end" no Xano e colar uma URL no site.
Nada aqui pede senha ou chave secreta no site: o Xano gera um token para cada pessoa que entra.

## 1. Criar o workspace

1. Crie uma conta em xano.com (o plano grátis serve para começar).
2. Crie um **Workspace** (ex.: `estudo-de-builds`).

## 2. Tabela `user` (já vem pronta)

O Xano cria a tabela `user` com `email` e `password`. Adicione um campo:

| Campo | Tipo | Padrão |
|---|---|---|
| `role` | text | `user` |

Depois de criar a sua conta pelo site, abra a tabela `user` no Xano e troque o seu `role` para `admin`.
Só quem tem `admin` vê o painel.

## 3. Tabelas novas

**`progress`** (progresso salvo de cada pessoa)

| Campo | Tipo |
|---|---|
| `user_id` | table reference → user |
| `data` | json |
| `updated_at` | timestamp |

**`build_request`** (pedidos de build)

| Campo | Tipo | Padrão |
|---|---|---|
| `link` | text | |
| `game` | text | |
| `class` | text | |
| `difficulty` | text | |
| `contact` | text | |
| `status` | text | `novo` |

(`id` e `created_at` o Xano cria sozinho.)

## 4. Endpoints (todos no mesmo API Group)

Use o grupo de autenticação que o Xano cria (ele já tem `auth/signup`, `auth/login` e `auth/me`).
Confira que `auth/me` devolve o campo `role`.

| Método e caminho | Precisa estar logado | O que faz |
|---|---|---|
| `POST /auth/signup` | não | já vem pronto (email, password) → `authToken` |
| `POST /auth/login` | não | já vem pronto → `authToken` |
| `GET /auth/me` | sim | já vem pronto; precisa devolver `id`, `email`, `role` |
| `GET /progress/me` | sim | Query `progress` onde `user_id` = `auth.id`, retorna 1 registro (ou nada) |
| `POST /progress/me` | sim | Input `data` (json). "Add or edit record" em `progress` por `user_id` = `auth.id`, com `updated_at` = agora. Retorna o registro |
| `POST /build_request` | não | Inputs `link`, `game`, `class`, `difficulty`, `contact`. "Add record" com `status` = `novo` |
| `GET /admin/build_requests` | sim | **Precondition**: `auth user role == admin` (senão erro 403). Query all `build_request` |
| `PATCH /admin/build_requests/{id}` | sim | Mesma precondition de admin. Input `status`. "Edit record" |

Importante: a checagem de admin tem que estar **no Xano** (precondition), não só no site.

Em **Settings → Authentication**, deixe o token valendo por bastante tempo (ex.: 30 dias), para ninguém ser deslogado todo dia.

Em **Settings → CORS**, libere `https://artcurvelo.github.io`.

## 5. Ligar no site

Copie a **URL base do API Group** (algo como `https://x1a2-b3c4-d5e6.n7.xano.io/api:AbCdEfGh`) e mande.
Ela vai em `window.POE2_XANO={base:'...'}` no `index.html`. Essa URL é pública por natureza: pode mandar no chat.

## Próxima etapa: builds da comunidade

Depois que as contas estiverem funcionando:

- Tabela `community_build` (autor, jogo, classe, título, tipo leveling/endgame, conteúdo, likes_count, created_at).
- Tabela `build_like` (user_id, build_id), com um like por pessoa.
- Endpoints para criar, listar (mais recentes, mais curtidas, em alta) e curtir/descurtir.
- No site: "Criar build", página da build, botão de like e rankings "Em alta" e "Mais curtidas".
