# GUIA DETALHADO: PUBLICAÇÃO NO STREAMLIT CLOUD

Sua pasta pronta para envio está em:
👉 c:\dell\Python\SEFAZ\deploy

---

⬇️ PASSO 1: GITHUB (ONDE GUARDAMOS O CÓDIGO)

1. Acesse https://github.com e entre na sua conta.
2. Clique no ícone "+" (topo direito) -> "New repository".
3. Nomeie como "monitor-sefaz" (ou o que preferir).
4. Marque como "Public" (obrigatório para contas grátis).
5. Clique em "Create repository".
6. Na próxima tela, clique no link azul pequeno "uploading an existing file".

---

⬇️ PASSO 2: ENVIAR ARQUIVOS

1. Abra a pasta `c:\dell\Python\SEFAZ\deploy` no seu Windows Explorer.
2. Selecione TUDO que está nela (inclusive a pasta .streamlit e a logo).
3. Arraste para a janela do navegador no GitHub.
4. Aguarde carregar as barras de progresso.
5. Role até o fim da página e clique no botão verde "Commit changes".

---

⬇️ PASSO 3: PUBLICAR (O DEPLOY)

1. Acesse https://share.streamlit.io
2. Faça login com sua conta do GitHub "Continue with GitHub".
3. Clique no botão "New app" (topo direito).
4. No campo "Repository", digite o nome que você criou (ex: monitor-sefaz).
5. O campo "Main file path" deve ser `app.py`.
6. Clique em "Deploy!".

---

🎉 PRONTO!

Aguarde uns instantes. O Streamlit vai instalar tudo e abrir seu site.
O link na barra de endereço (ex: https://monitor-sefaz.streamlit.app) é o seu link público oficial.
