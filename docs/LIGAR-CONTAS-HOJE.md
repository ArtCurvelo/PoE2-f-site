# Ligar as contas hoje (sem confirmação de e-mail), em 15 minutos

Nesta fase a pessoa cria a conta e **já entra na hora**, sem e-mail de confirmação. Não precisa de Gmail nem de SMTP agora.

1. **Supabase:** entre em supabase.com com o GitHub → **New project**:
   - Name: o nome do site;
   - Database Password: **Generate**, e guarde no gerenciador de senhas;
   - Region: **South America (São Paulo)**;
   - Create.
2. **Tabelas:** **SQL Editor → New query**. Cole todo o arquivo [`supabase-schema.sql`](supabase-schema.sql) → **Run**. Deve aparecer "Success".
3. **Login sem confirmação:** **Authentication → Sign In / Providers → Email**:
   - Enable Email provider: **ligado**;
   - **Confirm email: DESLIGADO**;
   - Minimum password length: **8**;
   - Save.
4. **Endereço do site:** **Authentication → URL Configuration**:
   - Site URL: `https://artcurvelo.github.io/PoE2-f-site/`
   - Redirect URLs: `https://artcurvelo.github.io/PoE2-f-site/**`
   - Save.
5. **Me mande** (Project Settings → API Keys / Data API):
   - a **Project URL** (`https://xxxx.supabase.co`);
   - a chave **anon / publishable**.

   **Nunca** mande a service_role, a secret key nem a senha do banco.

Pronto. Eu ligo no site, e "Entrar" e "Criar conta" passam a funcionar.

**O que ainda não funciona nesta fase:** "Esqueci minha senha", porque precisa de envio de e-mail. O site avisa que chega junto com a confirmação de e-mail.

Quando for ligar a confirmação, siga o [tutorial completo](TUTORIAL-CONTAS-E-EMAIL.md), etapas 2, 7 e 8, e veja o plano abaixo.

---

## Plano da próxima fase: confirmação com prazo de 30 dias

Como vai funcionar:
- As contas criadas **antes** continuam funcionando normalmente.
- Quando a confirmação for lançada, **toda conta sem e-mail confirmado** ganha **30 dias** para confirmar. O site mostra um aviso com a contagem de dias e um botão "Enviar e-mail de confirmação".
- Passados os 30 dias sem confirmar, a conta **perde o acesso ao progresso salvo**: não lê nem salva. O progresso continua guardado e não é apagado.
- Ao confirmar o e-mail, a pessoa volta a ter acesso a tudo na hora.
- Contas novas, criadas depois do lançamento, também têm 30 dias a partir da criação.

Detalhe técnico:
- Com "Confirm email" desligado, o Supabase marca todo e-mail como confirmado automaticamente. Por isso a confirmação de verdade vai usar uma tabela própria, `profiles`, com a data em que a pessoa confirmou.
- A trava dos 30 dias fica nas regras de segurança (RLS) do banco, não só no site. Assim ninguém consegue burlar.
