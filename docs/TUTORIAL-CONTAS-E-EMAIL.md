# Tutorial do zero: e-mail do site e contas (sem domínio próprio)

O site fica no **GitHub Pages**, no endereço:
**https://artcurvelo.github.io/PoE2-f-site/**

Sem domínio próprio, o jeito mais simples e grátis de enviar os e-mails de confirmação é:
- criar um **Gmail só para o site** (ex.: `nomedosite@gmail.com`);
- deixar o **Supabase** enviar os e-mails por esse Gmail.

O SendGrid não é necessário: ele [não tem mais plano grátis](https://www.twilio.com/en-us/changelog/sendgrid-free-plan), e sem domínio próprio os e-mails dele costumam cair no spam. Enviando pelo próprio Gmail, os e-mails chegam como e-mail normal.

Siga **na ordem**. Cada etapa usa algo da anterior.

> **Regra de ouro:** nenhuma senha ou chave secreta vai para o chat, para o GitHub ou para o código do site. Guarde tudo num gerenciador de senhas (o **Bitwarden** é grátis). A **única** chave que pode ir para o site é a **anon/publishable** do Supabase, que foi feita para ser pública.

---

## Etapa 0: prepare o gerenciador de senhas (5 min)

1. Crie uma conta em **bitwarden.com** (ou use o gerenciador do Google/Chrome, se preferir).
2. Crie uma pasta chamada `Site PoE2`. Tudo o que este tutorial mandar "guardar" vai nela.

---

## Etapa 1: escolha o nome do site (5 min)

1. Escolha o nome oficial. Curto e fácil de digitar.
2. Evite "PoE", "Path of Exile" e "Grinding Gear" no nome do e-mail: são marcas da GGG.
3. Veja se o Gmail com esse nome está livre (a própria tela de criação da etapa 2 avisa).
4. **Decida antes de seguir.** O nome aparece no remetente dos e-mails e trocar depois dá trabalho.

---

## Etapa 2: crie o Gmail do site (10 min)

1. Saia da sua conta pessoal ou abra uma **janela anônima**.
2. Vá em **accounts.google.com/signup**:
   - Nome: o nome do site;
   - endereço: `nomedosite@gmail.com`;
   - senha: gere uma forte e **guarde no gerenciador**;
   - telefone e e-mail de recuperação: use os seus, para não perder a conta.

### 2.1: ligue a verificação em duas etapas (obrigatório)

1. Entre no Gmail novo e abra **myaccount.google.com → Segurança**.
2. Em **"Como você faz login no Google"**, ative a **Verificação em duas etapas** (pelo celular).
3. Sem isso, o passo 2.2 não aparece.

### 2.2: crie a "senha de app" para o Supabase

1. Abra **myaccount.google.com/apppasswords**. Se pedir, entre de novo.
2. Em **Nome do app**, digite `Supabase` e clique em **Criar**.
3. O Google mostra uma senha de **16 letras**, em 4 blocos (ex.: `abcd efgh ijkl mnop`).
4. **Copie agora e guarde no gerenciador**, com o nome `Senha de app Gmail → Supabase`. Ela só aparece uma vez.
5. Ao colar no Supabase, use **sem os espaços**: `abcdefghijklmnop`.

> Essa senha de app **não é** a senha do Gmail. Se um dia ela vazar, apague-a nesta mesma página e crie outra: a senha do Gmail continua segura.

**Limite:** o Gmail envia até cerca de **500 e-mails por dia**. Para um fan site, é bastante.

---

## Etapa 3: crie o projeto no Supabase (10 min)

1. Entre em **supabase.com → Start your project** e faça login **com o GitHub** (a mesma conta do repositório).
2. Se pedir, crie uma **Organization**: nome à vontade, plano **Free**.
3. Clique em **New project**:
   - **Name**: o nome do site;
   - **Database Password**: clique em **Generate a password** e **guarde no gerenciador**;
   - **Region**: **South America (São Paulo)**;
   - clique em **Create new project**.
4. Espere 1–2 minutos até o projeto ficar pronto.

> No plano grátis, o Supabase **pausa** o projeto depois de cerca de 1 semana sem nenhum acesso. Se acontecer, entre no painel e clique em **Restore**: nada é perdido.

---

## Etapa 4: crie as tabelas (5 min)

1. No menu da esquerda: **SQL Editor → New query**.
2. Abra o arquivo **`docs/supabase-schema.sql`** deste repositório. No GitHub: clique no arquivo → botão **Copy raw file**.
3. Cole no editor e clique em **Run**. Deve aparecer `Success. No rows returned`.
4. Confira em **Table Editor**: devem existir **`progress`** e **`build_requests`**, as duas com o selo **RLS enabled**.

O que cada tabela guarda:
- **progress**: o progresso de cada conta. Cada pessoa só lê e muda o próprio.
- **build_requests**: os pedidos de build. Qualquer visitante envia, mas só você lê, pelo painel.

---

## Etapa 5: ligue o login por e-mail com confirmação (3 min)

1. **Authentication → Sign In / Providers** (em algumas versões: **Providers**) **→ Email**.
2. Deixe assim:
   - **Enable Email provider**: ligado;
   - **Confirm email**: **ligado** (é isso que exige o e-mail confirmado);
   - **Secure email change**: ligado;
   - **Minimum password length**: `8`.
3. Clique em **Save**.

---

## Etapa 6: endereço do site (2 min)

1. **Authentication → URL Configuration**.
2. **Site URL**: `https://artcurvelo.github.io/PoE2-f-site/`
3. Em **Redirect URLs → Add URL**, adicione: `https://artcurvelo.github.io/PoE2-f-site/**`
4. **Save**.

Se isso estiver errado, o link do e-mail de confirmação leva para o lugar errado.

---

## Etapa 7: envio de e-mails pelo Gmail (5 min)

1. **Authentication → Emails → SMTP Settings** (ou **Project Settings → Authentication → SMTP**).
2. Ligue **Enable Custom SMTP** e preencha:

   | Campo | Valor |
   |---|---|
   | Sender email | `nomedosite@gmail.com` |
   | Sender name | `Nome do Site` |
   | Host | `smtp.gmail.com` |
   | Port number | `587` |
   | Minimum interval between emails | deixe o padrão |
   | Username | `nomedosite@gmail.com` (o endereço inteiro) |
   | Password | a **senha de app** da etapa 2.2, **sem espaços** |

3. **Save**.
4. **Authentication → Rate Limits**: em **emails sent per hour**, coloque `100` e salve. O padrão é baixo.

> O **Sender email** tem que ser **o mesmo Gmail** do Username. Se for outro, o Gmail troca o remetente ou recusa.

---

## Etapa 8: e-mails em português (5 min)

1. **Authentication → Emails → Templates**.
2. **Confirm signup**:
   - **Subject**: `Confirme seu e-mail no Nome do Site`
   - **Body**: apague tudo e cole o conteúdo de **`docs/email-confirmar.html`**.
3. **Reset password** (ou **Reset Password**):
   - **Subject**: `Trocar a senha no Nome do Site`
   - **Body**: cole o conteúdo de **`docs/email-senha.html`**.
4. Os dois textos já usam o nome do site, Grimório. Se um dia mudar o nome, troque nos dois.
5. **Não mexa** em `{{ .ConfirmationURL }}`: é ele que vira o link do botão.
6. **Save** em cada um.

---

## Etapa 9: me mande os dados públicos (2 min)

1. **Project Settings** (engrenagem) **→ API Keys** e **Data API**.
2. Copie e me mande aqui no chat **só estas duas coisas**:
   - **Project URL**: algo como `https://abcdxyz.supabase.co`
   - a chave **anon** / **publishable**: começa com `eyJ…` ou `sb_publishable_…`
3. **NUNCA** mande:
   - a **service_role** ou a **secret key** (dão acesso total ao banco);
   - a senha do banco;
   - a senha de app do Gmail.
4. Eu coloco os dados no site, envio para o GitHub e as contas passam a funcionar em 1–2 minutos.

---

## Etapa 10: teste final (10 min)

Faça depois que eu avisar que liguei as contas.

1. Abra **https://artcurvelo.github.io/PoE2-f-site/** numa **janela anônima**.
2. Clique em **Entrar → Criar conta**, com um e-mail seu que **não seja** o Gmail do site.
3. O e-mail **"Confirme seu e-mail"** deve chegar em menos de 1 minuto, vindo de `Nome do Site <nomedosite@gmail.com>`. Se não chegar, olhe o spam.
4. Clique em **Confirmar meu e-mail**. O site abre e mostra **"E-mail confirmado! Sua conta está ativa."**
5. Mude o nível em **Meu personagem** (na build). No **celular**, entre na mesma conta: o nível deve aparecer igual.
6. Saia e teste **Esqueci minha senha** do começo ao fim.
7. Na página **Builds**, mande um **pedido de build** de teste.
8. No Supabase, **Table Editor → build_requests**: o pedido deve estar lá.
9. Se algo falhar, veja a seção **Problemas comuns**.

---

## Depois de pronto: o dia a dia

### Ver os pedidos de build

1. Supabase → **Table Editor → build_requests**.
2. Cada linha tem o link, a classe, o nível, a dificuldade e o contato (se a pessoa deixou).
3. Quando fizer a build, troque a coluna **status** de `novo` para `feito`: clique duas vezes na célula.
4. Me mande o link da build e eu monto a página traduzida.

### Ver quem tem conta

- Supabase → **Authentication → Users**: a lista de e-mails, a data de cadastro e se já confirmou.

### Apagar uma conta (se alguém pedir)

1. **Authentication → Users** → clique nos **⋯** da pessoa → **Delete user**.
2. O progresso dela é apagado junto, automaticamente.

### Quando o Gmail do site receber respostas

- Os e-mails saem do `nomedosite@gmail.com`. Se alguém responder, a resposta chega nele. Dê uma olhada de vez em quando, ou configure no Gmail do site o encaminhamento para o seu e-mail pessoal: **Configurações → Encaminhamento e POP/IMAP**.

### Atualizações do site

- Eu altero e envio para o GitHub, e o Pages atualiza sozinho em 1–2 minutos.
- Para conferir se publicou: no GitHub, aba **Actions** → "pages build and deployment" com ✓ verde.

---

## Problemas comuns

| Problema | Causa provável | Solução |
|---|---|---|
| Não aparece a página de "Senhas de app" | Verificação em duas etapas desligada | Ligue na etapa 2.1 e abra de novo myaccount.google.com/apppasswords |
| E-mail de confirmação não chega | Senha de app com espaço ou errada, ou Sender email diferente do Username | Confira a etapa 7. Em **Logs → Auth**, o Supabase mostra o motivo do erro |
| "Error sending confirmation email" no site | O mesmo da linha acima | O mesmo da linha acima |
| E-mail chega no spam | Primeiros envios de um Gmail novo | Marque "Não é spam" nos primeiros testes; melhora com o tempo |
| Link do e-mail abre página errada ou em branco | Site URL ou Redirect URLs | Corrija na etapa 6 |
| "Esse link expirou" | Link antigo ou usado duas vezes | Peça outro: "Criar conta" de novo com o mesmo e-mail, ou "Esqueci minha senha" |
| "Muitas tentativas" | Limite de e-mails por hora | Suba em **Authentication → Rate Limits** |
| Nada funciona, painel diz "Paused" | Projeto pausado por falta de uso | Clique em **Restore project** |
| Gmail bloqueou o envio | Passou de ~500 e-mails no dia | Espere 24 h |

---

## Se um dia quiser domínio próprio

Nada disto se perde. Com domínio, só muda:
- o endereço nas **etapas 6 e 10**;
- o envio na **etapa 7**: troca o Gmail por um serviço como Brevo, com o domínio autenticado.

O site e as contas continuam iguais.
