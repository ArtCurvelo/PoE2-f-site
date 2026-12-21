# Tutorial do zero: nome, domínio, e-mail e contas do site

Siga **na ordem**. Cada etapa depende da anterior. Se pular uma, é aí que dá o "recomeçar do zero".

Nos exemplos, troque:
- `seudominio.com.br` pelo domínio que você comprar;
- `Nome do Site` pelo nome oficial que você escolher.

> **Regra de ouro das senhas e chaves:** nenhuma senha ou chave secreta vai para o chat, para o GitHub ou para o código do site. Guarde tudo num gerenciador de senhas (Bitwarden é grátis). A **única** chave que pode ir para o site é a **anon/publishable** do Supabase, porque ela foi feita para ser pública.

---

## Visão geral: quem faz o quê

| Peça | Para que serve | Custo |
|---|---|---|
| **Domínio** (`seudominio.com.br`) | O endereço do site e dos e-mails | ~R$ 40/ano (.com.br) ou ~US$ 10/ano (.com) |
| **Cloudflare** | Cuida do DNS do domínio e **recebe** e-mails (repassa para o seu Gmail) | Grátis |
| **GitHub Pages** | Hospeda o site | Grátis |
| **Serviço de envio** (Brevo, Resend ou SendGrid) | **Envia** os e-mails de confirmação e de troca de senha | Brevo: grátis até 300/dia |
| **Supabase** | Cadastro, login e o progresso salvo de cada conta, mais os pedidos de build | Grátis |

### Sobre o SendGrid

O SendGrid **acabou com o plano grátis em 2025**. Hoje ele tem só um teste de 60 dias; depois disso é preciso pagar (a partir de cerca de US$ 20 por mês). Confira os valores atuais em sendgrid.com/pricing.

Por isso, este tutorial usa o **Brevo**, que tem plano grátis permanente de 300 e-mails por dia, o suficiente para um fan site. Se mesmo assim preferir o SendGrid, a **etapa 5B** mostra o que muda: só os dados de SMTP.

---

## Etapa 1: escolha o nome (antes de tudo)

1. Escolha o nome oficial do site. Curto, fácil de falar e de digitar. Evite "PoE", "Path of Exile" e "Grinding Gear" no domínio: são marcas da GGG, e um fan site fica mais seguro sem elas no endereço.
2. Veja se o domínio está livre:
   - `.com.br`: pesquise em **registro.br**;
   - `.com`: pesquise na Cloudflare (dash.cloudflare.com → Domain Registration → Register Domains).
3. Veja também se o nome está livre como @ no Discord, no YouTube e nas outras redes que pretende usar.
4. **Só avance quando o domínio estiver livre.** Trocar o nome depois obriga a refazer as etapas 3 a 7.

---

## Etapa 2: crie a conta na Cloudflare

1. Entre em **dash.cloudflare.com** e crie uma conta com o seu e-mail pessoal.
2. Ative a verificação em duas etapas: perfil → Authentication → Two-Factor.

---

## Etapa 3: compre o domínio e ligue na Cloudflare

### Opção A: domínio `.com` (o mais simples)

1. Na Cloudflare: **Domain Registration → Register Domains**, busque o nome e compre.
2. Pronto: o domínio já usa o DNS da Cloudflare. Pule para a etapa 4.

### Opção B: domínio `.com.br`

1. Compre no **registro.br**. Você precisa de CPF e de uma conta lá.
2. Na Cloudflare: **Add a domain** → digite `seudominio.com.br` → plano **Free** → continue.
3. A Cloudflare mostra **2 nameservers**, parecidos com `ana.ns.cloudflare.com` e `bob.ns.cloudflare.com`. Copie os dois.
4. No registro.br: abra o domínio → **DNS → Alterar servidores DNS** → cole os 2 nameservers → Salvar.
5. Espere a Cloudflare mostrar o domínio como **Active**. Pode levar de minutos a algumas horas; ela também manda um e-mail.
6. **Não siga para a etapa 4 antes do "Active".**

---

## Etapa 4: ponha o site no domínio (GitHub Pages)

1. Na Cloudflare, abra o domínio → **DNS → Records → Add record**. Crie os 4 registros abaixo. Em todos, o **Proxy status** deve ficar **DNS only** (nuvem cinza):

   | Type | Name | Content |
   |---|---|---|
   | A | `@` | `185.199.108.153` |
   | A | `@` | `185.199.109.153` |
   | A | `@` | `185.199.110.153` |
   | A | `@` | `185.199.111.153` |

2. Crie mais este registro, também com nuvem cinza:

   | Type | Name | Content |
   |---|---|---|
   | CNAME | `www` | `artcurvelo.github.io` |

3. No GitHub, abra o repositório **PoE2-f-site** → **Settings → Pages → Custom domain**. Digite `www.seudominio.com.br` e clique em **Save**.
4. Espere o aviso "DNS check successful" e marque **Enforce HTTPS**. O certificado pode levar até 1 hora.
5. Recomendado: na sua conta do GitHub, **Settings → Pages → Add a domain** e siga a verificação. Isso impede que outra pessoa use o seu domínio.
6. Me avise o domínio. Preciso manter o arquivo `CNAME` nos próximos envios e trocar o endereço do site nas configurações das contas.

---

## Etapa 5: o e-mail do site

São duas partes diferentes:
- **receber** e-mails (ex.: `contato@seudominio.com.br` chegando no seu Gmail);
- **enviar** os e-mails automáticos (ex.: `nao-responda@seudominio.com.br`).

### 5.1: receber (Cloudflare Email Routing, grátis)

1. Na Cloudflare, abra o domínio → **Email → Email Routing → Get started**.
2. Crie o endereço `contato` e escolha como destino o seu Gmail pessoal.
3. Confirme o e-mail de verificação que vai chegar no Gmail.
4. Deixe a Cloudflare **adicionar os registros MX e SPF** que ela sugerir: clique em "Add records automatically".
5. Teste: mande um e-mail de outra conta para `contato@seudominio.com.br`. Ele deve chegar no seu Gmail.

### 5.2: enviar (Brevo, recomendado)

1. Crie a conta em **brevo.com**. Use `contato@seudominio.com.br` como e-mail da conta: ele já chega no seu Gmail.
2. Ative a verificação em duas etapas.
3. Vá em **Senders, Domains & Dedicated IPs → Domains → Add a domain** e digite `seudominio.com.br`.
4. O Brevo mostra alguns registros (um **TXT** de código do Brevo, um **DKIM**, às vezes um segundo DKIM, e o **DMARC**). Para cada um:
   - Na Cloudflare: **DNS → Records → Add record**, com o mesmo **Type**, **Name** e **Content** que o Brevo mostrou, e **DNS only** (nuvem cinza).
   - Cuidado: no campo Name, a Cloudflare completa o domínio sozinha. Se o Brevo mostrar `mail._domainkey.seudominio.com.br`, digite só `mail._domainkey`.
   - Se o Brevo oferecer **"Authenticate automatically with Cloudflare"**, use: ele cria tudo sozinho.
5. **SPF:** só pode existir **um** registro TXT que começa com `v=spf1`. A Cloudflare já criou um na etapa 5.1. Não crie outro: **edite** o existente para incluir o Brevo, se o Brevo pedir. Exemplo:
   `v=spf1 include:_spf.mx.cloudflare.net include:spf.brevo.com ~all`
6. **DMARC:** se ainda não existir, crie um TXT com Name `_dmarc` e Content `v=DMARC1; p=none; rua=mailto:contato@seudominio.com.br`.
7. Volte ao Brevo e clique em **Verify/Authenticate**. Todos os itens devem ficar verdes. Se algum falhar, espere 30 minutos e tente de novo.
8. Em **Senders → Add a sender**, crie o remetente: nome `Nome do Site`, e-mail `nao-responda@seudominio.com.br`.
9. Em **SMTP & API → SMTP**, clique em **Generate a new SMTP key**. Dê o nome `supabase` e **copie a chave para o gerenciador de senhas**: ela só aparece uma vez. Anote também o **Login** do SMTP, que aparece na mesma tela. Ele **não** é o seu e-mail; parece `xxxx@smtp-brevo.com`.

### 5B: se escolher o SendGrid em vez do Brevo

Os passos são equivalentes:
- **Settings → Sender Authentication → Authenticate Your Domain**, com os registros CNAME na Cloudflare em nuvem cinza;
- **Settings → API Keys → Create API Key** (permissão "Mail Send"), guardada no gerenciador de senhas.

Na etapa 6.5 os dados ficam: host `smtp.sendgrid.net`, porta `587`, usuário `apikey` (literalmente essa palavra), senha = a API key. Lembre que ele é pago depois de 60 dias.

---

## Etapa 6: Supabase (contas e progresso)

### 6.1: crie o projeto

1. Entre em **supabase.com** com a sua conta do GitHub.
2. **New project**:
   - nome: o nome do site;
   - **Database Password**: clique em Generate e **guarde no gerenciador de senhas**;
   - **Region**: South America (São Paulo).
3. Espere o projeto ficar pronto (1–2 min).

### 6.2: crie as tabelas

1. Menu da esquerda: **SQL Editor → New query**.
2. Abra o arquivo `docs/supabase-schema.sql` deste repositório, copie tudo, cole e clique em **Run**. Deve aparecer "Success. No rows returned".
3. Confira em **Table Editor**: devem existir as tabelas `progress` e `build_requests`, ambas com o selo **RLS enabled**.

### 6.3: login por e-mail

1. **Authentication → Sign In / Providers → Email**:
   - **Enable Email provider**: ligado;
   - **Confirm email**: **ligado** (é isso que exige e-mail revisado);
   - **Minimum password length**: `8`.
2. Salve.

### 6.4: endereços do site

1. **Authentication → URL Configuration**:
   - **Site URL**: `https://www.seudominio.com.br/` (enquanto não tiver domínio, use `https://artcurvelo.github.io/PoE2-f-site/`);
   - **Redirect URLs**: adicione os dois endereços, cada um terminando em `/**`:
     - `https://www.seudominio.com.br/**`
     - `https://artcurvelo.github.io/PoE2-f-site/**`
2. Salve. Se o endereço estiver errado aqui, o link do e-mail de confirmação leva para o lugar errado.

### 6.5: ligue o envio de e-mails

1. **Authentication → Emails → SMTP Settings → Enable Custom SMTP**:
   - **Sender email**: `nao-responda@seudominio.com.br`
   - **Sender name**: `Nome do Site`
   - **Host**: `smtp-relay.brevo.com`
   - **Port**: `587`
   - **Username**: o Login do SMTP do Brevo (o `xxxx@smtp-brevo.com`)
   - **Password**: a SMTP key do Brevo (cole direto do gerenciador de senhas)
2. Salve.
3. **Authentication → Rate Limits**: suba o limite de e-mails por hora para `100`. O padrão é baixo.

### 6.6: e-mails em português

1. **Authentication → Emails → Templates**.
2. **Confirm signup**: assunto `Confirme seu e-mail no Nome do Site`. No corpo, cole o conteúdo de `docs/email-confirmar.html`.
3. **Reset password**: assunto `Trocar a senha no Nome do Site`. No corpo, cole `docs/email-senha.html`.
4. Troque "Estudo PoE2" pelo nome oficial nos dois textos. Mantenha o `{{ .ConfirmationURL }}` exatamente como está: é ele que vira o link.

### 6.7: me mande os dados públicos

1. **Project Settings → API Keys** (ou **Data API**).
2. Copie e me mande:
   - **Project URL** (ex.: `https://abcdxyz.supabase.co`);
   - a chave **anon** / **publishable** (começa com `eyJ…` ou `sb_publishable_…`).
3. **NUNCA** mande a **service_role** nem a **secret key**. Elas dão acesso total ao banco.
4. Eu coloco a URL e a chave no site, envio para o GitHub e as contas passam a funcionar.

---

## Etapa 7: teste final (depois que eu ligar as contas)

1. Abra o site numa **aba anônima** → **Entrar → Criar conta** com um e-mail seu.
2. O e-mail de confirmação deve chegar em menos de 1 minuto, **fora do spam**, enviado por `nao-responda@seudominio.com.br`.
3. Clique no link. O site abre e mostra "E-mail confirmado".
4. Mude o nível em "Meu personagem". Abra o site em outro aparelho, entre na mesma conta: o nível deve aparecer igual.
5. Teste "Esqueci minha senha".
6. Mande um pedido de build e confira no Supabase: **Table Editor → build_requests**.
7. Se o e-mail caiu no spam: confira no Brevo se o domínio está todo verde (DKIM e DMARC).

---

## Problemas comuns

| Problema | Causa provável | Solução |
|---|---|---|
| Domínio não fica "Active" na Cloudflare | Nameservers errados no registro.br | Confira letra por letra; espere até 24 h |
| GitHub diz "DNS check unsuccessful" | Nuvem laranja ou registro faltando | Deixe os registros A e CNAME em **DNS only** |
| E-mail de confirmação não chega | SMTP errado ou limite atingido | Supabase → **Logs → Auth**: a mensagem diz o motivo |
| E-mail chega no spam | Domínio não autenticado | Brevo → Domains: tudo verde; um só SPF |
| Link do e-mail abre o site errado | Site URL ou Redirect URLs | Corrija na etapa 6.4 |
| "Email link is invalid or has expired" | Link usado duas vezes ou antigo | Peça outro: "Criar conta" de novo ou "Esqueci minha senha" |
