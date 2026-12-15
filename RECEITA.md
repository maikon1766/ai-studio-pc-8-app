# 🧬 Receita para recriar: AI Studio PC

_Gerada sem IA, lendo 54 arquivo(s). Serve para remontar este app como HTML modular — com qualquer IA, um arquivo por vez._

## 1. O que é

- **Nome:** AI Studio PC
- **Partes de código:** 44 (2 tela, 42 logica, 0 servidor, 0 dados, 0 estilo)
- **Tem servidor (rotas /api):** não — dá para ser só HTML
- **Peças de fora (bibliotecas):** child_process, crypto, electron, fs, http, msedge-tts, net, os, path, ws

## 2. Estrutura modular proposta

```
index.html            ← a página; chama os módulos NA ORDEM
css/app.css           ← o visual
js/00-core.js         ← a "locomotiva": cria window.APP (registrar, guardar, avisar)
js/10-ais-tudo.js     ← AI Studio — ais-tudo.js (08/12-L) 🌓 Claro/escuro com um toque (só os  (era app/js/ais-tudo.js)
js/15-baixar-seguro.js← AI Studio — baixar-seguro.js (11/12-A): todo "baixar" do app passa por (era app/js/baixar-seguro.js)
js/20-celular-firme.js← AI Studio — celular-firme.js (06/12-G) 1) CABEÇALHO NO CELULAR: antes, (era app/js/celular-firme.js)
js/25-conversa-celular.js← AI Studio — conversa-celular.js · 🗨 CONVERSA MAIS FÁCIL NO CELULAR (0 (era app/js/conversa-celular.js)
js/30-economico.js    ← 💰 Modo econômico — AI Studio (04/12) O que mais gastava crédito: mand (era app/js/economico.js)
js/35-editor-projeto.js← 💻 Editor ↔ Projeto ↔ Terminal — AI Studio (04/12) O 💻 Editor agora t (era app/js/editor-projeto.js)
js/40-ferramentas-extras.js← AI Studio — ferramentas-extras.js (10/12-G): as ferramentas soltas ago (era app/js/ferramentas-extras.js)
js/45-github-projeto.js← AI Studio — github-projeto.js (10/12): 🐙 PROJETO DO GITHUB, igual ao  (era app/js/github-projeto.js)
js/50-juridico-motor.js← AI Studio — juridico-motor.js (gerado da Oficina SK; + regras regex):  (era app/js/juridico-motor.js)
js/55-kits-terminal.js← Kits do terminal (Meu Chat): voz, servir, juntar, dividir, faxina — em (era app/js/kits-terminal.js)
js/60-modo-juridico.js← AI Studio — modo-juridico.js (13/12-A) · ⚖️ MODO JURÍDICO O mesmo jeit (era app/js/modo-juridico.js)
js/65-pacotes.js      ← AI Studio — pacotes.js (05/12) 📚 PACOTES DE INSTRUÇÃO que você LIGA q (era app/js/pacotes.js)
js/70-partes-juntar.js← AI Studio — partes-juntar.js · ✂️ DIVIDIR e 🧩 JUNTAR, DENTRO do chat  (era app/js/partes-juntar.js)
js/75-pc-acoes.js     ← AI Studio — pc-acoes.js (01/12) ⚡ AÇÕES NO TERMINAL, num toque — o "te (era app/js/pc-acoes.js)
js/80-pc-extras.js    ← logica (era app/js/pc-extras.js)
js/85-ponte-pai.js    ← 🔗 Ponte com quem abriu o AI Studio (Caça-Bug, jurídico…) — 04/12 Fala (era app/js/ponte-pai.js)
js/90-previa-viva.js  ← AI Studio — previa-viva.js (11/12-A) · 👁 PRÉVIA QUE RODA PROJETO MODU (era app/js/previa-viva.js)
js/91-receitas-guardar.js← 💾 GUARDAR E PUXAR AS RECEITAS — igual no AI Studio, no Caça-Bug, no M (era app/js/receitas-guardar.js)
js/92-receitas-leitor.js← receitas-leitor.js (13/12-A) · 📜 lê receita de QUALQUER jeito que a I (era app/js/receitas-leitor.js)
js/93-receitas-prontas.js← AI Studio — receitas-prontas.js (13/12): as receitas que já vêm dentro (era app/js/receitas-prontas.js)
js/94-receitas.js     ← logica (era app/js/receitas.js)
js/95-repo-ais.js     ← AI Studio — repo-ais.js (05/12): ☁️ o repositório do GitHub como banco (era app/js/repo-ais.js)
js/96-rodar-projeto.js← ▶ Rodar meu projeto · 🧩 Juntar num HTML — AI Studio (04/12) Um lugar  (era app/js/rodar-projeto.js)
js/97-saldo-comum.js  ← 💳 SALDO E PREÇO — comum ao AI Studio e ao Meu Chat (05/12) - Você col (era app/js/saldo-comum.js)
js/98-sk-repo.js      ← ☁️ REPOSITÓRIO COMO BANCO — comum aos apps (05/12) Igual ao da Replit: (era app/js/sk-repo.js)
js/98-tela-compacta.js← AI Studio — tela-compacta.js (06/12-J) Mais espaço para ver a conversa (era app/js/tela-compacta.js)
js/98-terminal-chat.js← AI Studio — terminal-chat.js (06/12-I) · ⌨️ TERMINAL NO CHAT (liga e d (era app/js/terminal-chat.js)
js/98-voz-ais.js      ← AI Studio — voz-ais.js (05/12): liga o 🎙 Conversar por voz (SK_VOZ) n (era app/js/voz-ais.js)
js/98-voz-conversa.js ← 🎙 CONVERSAR POR VOZ — comum ao ⚡ AI Studio e ao 💬 Chat oficial (05/1 (era app/js/voz-conversa.js)
js/98-zip-indice.js   ← 📑 Índice do zip — AI Studio (04/12) Antes de mandar um projeto .zip p (era app/js/zip-indice.js)
js/98-juntar.js       ← -*- coding: utf-8 -*- (era app/kits/juntar.py)
js/98-organizar.js    ← -*- coding: utf-8 -*- (era app/kits/organizar.py)
js/98-servir.js       ← -*- coding: utf-8 -*- (era app/kits/servir.py)
js/98-voz-francisco.js← !/usr/bin/env python3 -*- coding: utf-8 -*- (era app/kits/voz-francisco.py)
js/98-segredos.js     ← 🛡 SEGREDOS (20/11) — reconhece CHAVES SECRETAS para elas não irem par (era app/lib/segredos.js)
js/98-ponte.js        ← Ponte de arquivos do Mini SK — no PC, o próprio programa liga (no celu (era electron/ponte.cjs)
js/98-terminal.js     ← Terminal do computador para o Mini SK — fala o mesmo "idioma" do ttyd  (era electron/terminal.cjs)
js/98-saude.js        ← 🩺 Saúde do computador — para o Mini SK para PC. Mostra, em português  (era electron/saude.cjs)
js/98-voz.js          ← 🗣 voz.cjs — a voz Francisco GRÁTIS, já DENTRO do programa do PC (não  (era electron/voz.cjs)
js/98-preload-nav.js  ← 🌐 o Navegador do Mini SK só pode pedir uma coisa ao programa: abrir a (era electron/preload-nav.cjs)
js/98-preload.js      ← Conta para o Mini SK que ele está no PC (terminal e ponte já ligados p (era electron/preload.cjs)
js/98-app.js          ← AI Studio PC — Título (era app/index.html)
js/98-navegador.js    ← 🌐 Navegador — Mini SK (era electron/navegador.html)
js/99-app.js          ← o último: monta a tela com o que embarcou
```

## 3. As partes, uma por uma

| # | Era | Vira | Tipo | O que faz | Usa |
|---|---|---|---|---|---|
| 1 | `app/js/ais-tudo.js` | `js/10-ais-tudo.js` | logica | AI Studio — ais-tudo.js (08/12-L) 🌓 Claro/escuro com um toque (só os temas simples). 🧰 K | — |
| 2 | `app/js/baixar-seguro.js` | `js/15-baixar-seguro.js` | logica | AI Studio — baixar-seguro.js (11/12-A): todo "baixar" do app passa por aqui. No celular ap | — |
| 3 | `app/js/celular-firme.js` | `js/20-celular-firme.js` | logica | AI Studio — celular-firme.js (06/12-G) 1) CABEÇALHO NO CELULAR: antes, os botões extras (? | — |
| 4 | `app/js/conversa-celular.js` | `js/25-conversa-celular.js` | logica | AI Studio — conversa-celular.js · 🗨 CONVERSA MAIS FÁCIL NO CELULAR (05/12) 1) Código/arqu | — |
| 5 | `app/js/economico.js` | `js/30-economico.js` | logica | 💰 Modo econômico — AI Studio (04/12) O que mais gastava crédito: mandar até 32 mil tokens | — |
| 6 | `app/js/editor-projeto.js` | `js/35-editor-projeto.js` | logica | 💻 Editor ↔ Projeto ↔ Terminal — AI Studio (04/12) O 💻 Editor agora trabalha com PROJETO, | — |
| 7 | `app/js/ferramentas-extras.js` | `js/40-ferramentas-extras.js` | logica | AI Studio — ferramentas-extras.js (10/12-G): as ferramentas soltas agora vêm DENTRO do app | — |
| 8 | `app/js/github-projeto.js` | `js/45-github-projeto.js` | logica | AI Studio — github-projeto.js (10/12): 🐙 PROJETO DO GITHUB, igual ao ☁️ do Meu Chat. • 📦 | — |
| 9 | `app/js/juridico-motor.js` | `js/50-juridico-motor.js` | logica | AI Studio — juridico-motor.js (gerado da Oficina SK; + regras regex): o motor do processo  | — |
| 10 | `app/js/kits-terminal.js` | `js/55-kits-terminal.js` | logica | Kits do terminal (Meu Chat): voz, servir, juntar, dividir, faxina — embutidos | — |
| 11 | `app/js/modo-juridico.js` | `js/60-modo-juridico.js` | logica | AI Studio — modo-juridico.js (13/12-A) · ⚖️ MODO JURÍDICO O mesmo jeito do AI Studio (impo | — |
| 12 | `app/js/pacotes.js` | `js/65-pacotes.js` | logica | AI Studio — pacotes.js (05/12) 📚 PACOTES DE INSTRUÇÃO que você LIGA quando quer (desligad | — |
| 13 | `app/js/partes-juntar.js` | `js/70-partes-juntar.js` | logica | AI Studio — partes-juntar.js · ✂️ DIVIDIR e 🧩 JUNTAR, DENTRO do chat (06/12) Substitui a  | — |
| 14 | `app/js/pc-acoes.js` | `js/75-pc-acoes.js` | logica | AI Studio — pc-acoes.js (01/12) ⚡ AÇÕES NO TERMINAL, num toque — o "terminal completo" do  | — |
| 15 | `app/js/pc-extras.js` | `js/80-pc-extras.js` | logica | $id, tokenTerm, virouPC, acharTerminalPC | — |
| 16 | `app/js/ponte-pai.js` | `js/85-ponte-pai.js` | logica | 🔗 Ponte com quem abriu o AI Studio (Caça-Bug, jurídico…) — 04/12 Fala a mesma "língua" do | — |
| 17 | `app/js/previa-viva.js` | `js/90-previa-viva.js` | logica | AI Studio — previa-viva.js (11/12-A) · 👁 PRÉVIA QUE RODA PROJETO MODULAR Pega TODOS os ar | — |
| 18 | `app/js/receitas-guardar.js` | `js/91-receitas-guardar.js` | logica | 💾 GUARDAR E PUXAR AS RECEITAS — igual no AI Studio, no Caça-Bug, no Mini SK e no Jurídico | — |
| 19 | `app/js/receitas-leitor.js` | `js/92-receitas-leitor.js` | logica | receitas-leitor.js (13/12-A) · 📜 lê receita de QUALQUER jeito que a IA mandar Aceita: o . | — |
| 20 | `app/js/receitas-prontas.js` | `js/93-receitas-prontas.js` | logica | AI Studio — receitas-prontas.js (13/12): as receitas que já vêm dentro | — |
| 21 | `app/js/receitas.js` | `js/94-receitas.js` | logica | $id, toast, esc, pausa | — |
| 22 | `app/js/repo-ais.js` | `js/95-repo-ais.js` | logica | AI Studio — repo-ais.js (05/12): ☁️ o repositório do GitHub como banco (SK_REPO). ⬆ manda  | — |
| 23 | `app/js/rodar-projeto.js` | `js/96-rodar-projeto.js` | logica | ▶ Rodar meu projeto · 🧩 Juntar num HTML — AI Studio (04/12) Um lugar só para jogar o códi | — |
| 24 | `app/js/saldo-comum.js` | `js/97-saldo-comum.js` | logica | 💳 SALDO E PREÇO — comum ao AI Studio e ao Meu Chat (05/12) - Você coloca QUANTO DE CRÉDIT | — |
| 25 | `app/js/sk-repo.js` | `js/98-sk-repo.js` | logica | ☁️ REPOSITÓRIO COMO BANCO — comum aos apps (05/12) Igual ao da Replit: você põe o token do | — |
| 26 | `app/js/tela-compacta.js` | `js/98-tela-compacta.js` | logica | AI Studio — tela-compacta.js (06/12-J) Mais espaço para ver a conversa no celular: - a lin | — |
| 27 | `app/js/terminal-chat.js` | `js/98-terminal-chat.js` | logica | AI Studio — terminal-chat.js (06/12-I) · ⌨️ TERMINAL NO CHAT (liga e desliga) Ligado: o te | — |
| 28 | `app/js/voz-ais.js` | `js/98-voz-ais.js` | logica | AI Studio — voz-ais.js (05/12): liga o 🎙 Conversar por voz (SK_VOZ) neste chat. Usa a IA  | — |
| 29 | `app/js/voz-conversa.js` | `js/98-voz-conversa.js` | logica | 🎙 CONVERSAR POR VOZ — comum ao ⚡ AI Studio e ao 💬 Chat oficial (05/12) Igual ao do juríd | — |
| 30 | `app/js/zip-indice.js` | `js/98-zip-indice.js` | logica | 📑 Índice do zip — AI Studio (04/12) Antes de mandar um projeto .zip para a IA, mostra a l | — |
| 31 | `app/kits/juntar.py` | `js/98-juntar.js` | logica | -*- coding: utf-8 -*- | x.css, x.js |
| 32 | `app/kits/organizar.py` | `js/98-organizar.js` | logica | -*- coding: utf-8 -*- | — |
| 33 | `app/kits/servir.py` | `js/98-servir.js` | logica | -*- coding: utf-8 -*- | — |
| 34 | `app/kits/voz-francisco.py` | `js/98-voz-francisco.js` | logica | !/usr/bin/env python3 -*- coding: utf-8 -*- | — |
| 35 | `app/lib/segredos.js` | `js/98-segredos.js` | logica | 🛡 SEGREDOS (20/11) — reconhece CHAVES SECRETAS para elas não irem parar no chat, na IA ne | — |
| 36 | `electron/ponte.cjs` | `js/98-ponte.js` | logica | Ponte de arquivos do Mini SK — no PC, o próprio programa liga (no celular, roda no Termux) | — |
| 37 | `electron/terminal.cjs` | `js/98-terminal.js` | logica | Terminal do computador para o Mini SK — fala o mesmo "idioma" do ttyd (o do Termux), então | — |
| 38 | `electron/saude.cjs` | `js/98-saude.js` | logica | 🩺 Saúde do computador — para o Mini SK para PC. Mostra, em português simples: espaço nos  | — |
| 39 | `electron/voz.cjs` | `js/98-voz.js` | logica | 🗣 voz.cjs — a voz Francisco GRÁTIS, já DENTRO do programa do PC (não precisa de Python).  | — |
| 40 | `electron/main.cjs` | css/app.css | logica | Mini SK para PC — abre o Mini SK numa janela própria e liga, por dentro: - o 💻 Terminal d | ponte.cjs, terminal.cjs, saude.cjs, voz.cjs |
| 41 | `electron/preload-nav.cjs` | `js/98-preload-nav.js` | logica | 🌐 o Navegador do Mini SK só pode pedir uma coisa ao programa: abrir a página no navegador | — |
| 42 | `electron/preload.cjs` | `js/98-preload.js` | logica | Conta para o Mini SK que ele está no PC (terminal e ponte já ligados pelo programa) | — |
| 43 | `app/index.html` | `js/98-app.js` | tela | AI Studio PC — Título | jszip.min.js, segredos.js, pc-extras.js, pc-acoes.js |
| 44 | `electron/navegador.html` | `js/98-navegador.js` | tela | 🌐 Navegador — Mini SK | — |

## 4. Montar passo a passo (cada bloco é um pedido pronto: 📋 Copiar → colar na IA)

### Passo 0 — combinar as regras com a IA

```text
Vamos recriar o app "AI Studio PC" como HTML MODULAR, que abre pelo index.html, sem servidor e sem nada da Replit.
Regras: (1) index.html chama os arquivos js/ na ordem, antes do </body>; (2) js/00-core.js cria window.APP com APP.registrar(modulo), APP.guardar(chave, valor) em IndexedDB/localStorage e APP.avisar(texto); (3) cada arquivo js/NN-nome.js cuida de UM assunto, começa com (function (APP) { e termina com })(window.APP); (4) js/99-app.js vem por último e monta a tela com os módulos registrados; (5) textos em português do Brasil.
Vou pedir UM arquivo por vez. Responda só com o arquivo completo, sem cortar nada. Primeiro: crie index.html, css/app.css e js/00-core.js.
```

### Passo 1 — `js/10-ais-tudo.js` (era `app/js/ais-tudo.js`, 119 linhas)

```text
Crie js/10-ais-tudo.js. Ele faz: AI Studio — ais-tudo.js (08/12-L) 🌓 Claro/escuro com um toque (só os temas simples). 🧰 Kits na barra do ⌨️ terminal: 🌐 Servir · 🔗 Juntar · ✂️ Dividir · 🗣 Voz · 🦙 Ollama · 🧹 Faxina · 🚀 Forçar abrir · 👁 portas (celular: Termux; computador: o terminal do programa).
No app original ele tinha estas funções/partes: $id, toast, pausa, PCX, NO_PC, lerTema, aplicarTema, botaoTema, escolher, projeto, b64, ponte, mandar, garantir, arquivo, mandarProjeto, ver, kitsNoTerminal.
Ele chamava estes endereços: http://127.0.0.1:. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 2 — `js/15-baixar-seguro.js` (era `app/js/baixar-seguro.js`, 29 linhas)

```text
Crie js/15-baixar-seguro.js. Ele faz: AI Studio — baixar-seguro.js (11/12-A): todo "baixar" do app passa por aqui. No celular aparece: ⬇ Baixar  ou  📤 Enviar/Salvar (Drive, WhatsApp, Arquivos) — o que funcionar no seu aparelho.
No app original ele tinha estas funções/partes: fim.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 3 — `js/20-celular-firme.js` (era `app/js/celular-firme.js`, 61 linhas)

```text
Crie js/20-celular-firme.js. Ele faz: AI Studio — celular-firme.js (06/12-G) 1) CABEÇALHO NO CELULAR: antes, os botões extras (👁 🎙 📚 ☁️ 💳) espremiam a faixa de rolar até ela ficar com largura ZERO — sumiam a IA, o modelo, o 💻 Projeto, o ⌨️ Terminal e o ⚙️. Agora, em tela estreita, o cabeçalho.
No app original ele tinha estas funções/partes: estreito, arrumar, iniciar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 4 — `js/25-conversa-celular.js` (era `app/js/conversa-celular.js`, 86 linhas)

```text
Crie js/25-conversa-celular.js. Ele faz: AI Studio — conversa-celular.js · 🗨 CONVERSA MAIS FÁCIL NO CELULAR (05/12) 1) Código/arquivo GRANDE na resposta chega FECHADO (um "módulo"): 📄 nome · N linhas · ▸ Abrir · 📋 Copiar · 💾 Baixar · ↗ Editor. 2) Mensagem sua muito comprida (arquivo colado) aparece encurtada: ▾ Ver tudo.
No app original ele tinha estas funções/partes: nomeDo, embrulhar, encurtar, botao, comecar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 5 — `js/30-economico.js` (era `app/js/economico.js`, 76 linhas)

```text
Crie js/30-economico.js. Ele faz: 💰 Modo econômico — AI Studio (04/12) O que mais gastava crédito: mandar até 32 mil tokens de conversa antiga em CADA mensagem, 6 lembranças do cérebro e um resumo automático (que é mais uma chamada paga). Agora (uma vez só, sem mexer nas suas chaves): até 12 mil tokens por mensagem, 3 lembranças,.
No app original ele tinha estas funções/partes: limpo, aplicar, esc, tok, mostrar, botao.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 6 — `js/35-editor-projeto.js` (era `app/js/editor-projeto.js`, 183 linhas)

```text
Crie js/35-editor-projeto.js. Ele faz: 💻 Editor ↔ Projeto ↔ Terminal — AI Studio (04/12) O 💻 Editor agora trabalha com PROJETO, não só com um arquivo: • 📦 Projeto: traz um zip, vários arquivos, uma pasta ou o projeto do Caça-Bug — CADA ARQUIVO VIRA UMA ABA com o caminho certo (css/estilo.css, js/app.js…), sem embolar. Projeto grande abre o 📑 índice para escolher.
No app original ele tinha estas funções/partes: toast, _pausa, _aviso, _grande, langDe, tirarPastaDeFora, lerArquivos, doCacaBug, carregarNoEditor, projetoDasAbas, rodar, baixarZip, noTerminal, trazerDoPC, indice, escolherFonte, temCB, lidar.
Ele chamava estes endereços: http://127.0.0.1:. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 7 — `js/40-ferramentas-extras.js` (era `app/js/ferramentas-extras.js`, 30 linhas)

```text
Crie js/40-ferramentas-extras.js. Ele faz: AI Studio — ferramentas-extras.js (10/12-G): as ferramentas soltas agora vêm DENTRO do app. Abrem numa aba própria (tela cheia), sem janelinha.
No app original ele tinha estas funções/partes: esc, norm, achar, resolver, ehPacote, pacoteDe, carregarBabel, b64, visita, useSk, createRoot, fazerMapa, usadas, montar, aviso, desc, pulo, fmt.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 8 — `js/45-github-projeto.js` (era `app/js/github-projeto.js`, 132 linhas)

```text
Crie js/45-github-projeto.js. Ele faz: AI Studio — github-projeto.js (10/12): 🐙 PROJETO DO GITHUB, igual ao ☁️ do Meu Chat. • 📦 Projeto → 🐙 Do GitHub: aparece a lista dos seus repositórios (os 100 mais recentes); toca num → cada arquivo vira uma ABA (o projeto fica separado em partes, do jeito que está no repositório). Nada fica guardado no aparelho além das abas. • ▶ Rodar (já existe) abre na tela ou manda para o PC/Termux.
No app original ele tinha estas funções/partes: esc, token, janela, pedirToken, abrir, pintar, arvoreDe, blob, baixarArq, tam, menuRepo, trazer, mandar, b64, botao, titulo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 9 — `js/50-juridico-motor.js` (era `app/js/juridico-motor.js`, 179 linhas)

```text
Crie js/50-juridico-motor.js. Ele faz: AI Studio — juridico-motor.js (gerado da Oficina SK; + regras regex): o motor do processo da Oficina SK (ler PDF/Word + separar peças, limpar, datar, ordenar). Mesmo código da Oficina, com um "OF" mínimo.
No app original ele tinha estas funções/partes: lerPdf, lerDocx, dataBr, escRe, trecho, organizar, limpar, titulo, paraIA, textoLimpo, paginaHtml.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 10 — `js/55-kits-terminal.js` (era `app/js/kits-terminal.js`, 3 linhas)

```text
Crie js/55-kits-terminal.js. Ele faz: Kits do terminal (Meu Chat): voz, servir, juntar, dividir, faxina — embutidos.
No app original ele tinha estas funções/partes: _listar, _falar, Voz, _cabecalhos, do_OPTIONS, _json, _pedido, do_GET, do_POST, _tratar, log_message, achar_site, porta_da_pasta, abrir_janela, main, Pagina, __init__, send_head.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 11 — `js/60-modo-juridico.js` (era `app/js/modo-juridico.js`, 276 linhas)

```text
Crie js/60-modo-juridico.js. Ele faz: AI Studio — modo-juridico.js (13/12-A) · ⚖️ MODO JURÍDICO O mesmo jeito do AI Studio (importar → rodar → IA), só que para PROCESSO: 📥 Entrada  — PDF (um ou vários), Word, .txt, imagens, .zip, ou do 🐙 repositório. Páginas que são FOTO: 📷 OCR (lê a imagem) aqui mesmo.
No app original ele tinha estas funções/partes: $id, toast, pausa, pdf, lerArquivo, semTexto, ocrPaginas, tokenGH, doRepositorio, temT, noPC, ehCel, ondeT, ligadoT, esperar, ligarT, PASTA, gravarNoTerminal.
Ele chamava estes endereços: https://api.github.com. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 12 — `js/65-pacotes.js` (era `app/js/pacotes.js`, 110 linhas)

```text
Crie js/65-pacotes.js. Ele faz: AI Studio — pacotes.js (05/12) 📚 PACOTES DE INSTRUÇÃO que você LIGA quando quer (desligados = não vai nada, não gasta): 🖥 Terminal — a IA já sabe escrever os comandos do jeito que o app roda (Windows no PC, Termux no celular). 📦 Montar projeto — a IA separa o projeto em arquivos, cada um com o nome, pronto para 🧩 Juntar e ▶ Rodar.
No app original ele tinha estas funções/partes: ler, gravar, noPC, tok, toast, textoLigado, painel, pintar, chip, chipSaldo, pausa, garantirTerminal, rodar, salvar, botoes.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 13 — `js/70-partes-juntar.js` (era `app/js/partes-juntar.js`, 108 linhas)

```text
Crie js/70-partes-juntar.js. Ele faz: AI Studio — partes-juntar.js · ✂️ DIVIDIR e 🧩 JUNTAR, DENTRO do chat (06/12) Substitui a 🧰 Ferramentas (que abria páginas HTML separadas e ficava branca). Tudo aqui é JS do próprio AI Studio — abre em qualquer lugar. ✂️ Dividir: texto/arquivo grande → partes do tamanho que você escolhe →.
No app original ele tinha estas funções/partes: toast, esc, lerTam, gravarTam, dividir, pCaixa, baixar, copiar, abrir, pintar, digitou, mudou, clique, botao.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 14 — `js/75-pc-acoes.js` (era `app/js/pc-acoes.js`, 106 linhas)

```text
Crie js/75-pc-acoes.js. Ele faz: AI Studio — pc-acoes.js (01/12) ⚡ AÇÕES NO TERMINAL, num toque — o "terminal completo" do Laboratório, dentro do AI Studio: 📱 Celular (Termux): 🧰 Verificar e instalar · 🦙 Ligar Ollama · 🦙 Modelos · 🗣 Voz Francisco · 🧹 Faxina do celular · 📦 Kits 💻 PC: 🧰 Verificar e instalar · 🦙 Ligar Ollama · 🦙 Modelos · 🩺 Saúde do PC · 🧹 Limpar temporários / cache do npm · 📦 Kits.
No app original ele tinha estas funções/partes: $id, toast, pausa, ligado, mandar, escrever, b64, kit, escreverArquivo, precisaLigado, barra.
Ele chamava estes endereços: kits/. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 15 — `js/80-pc-extras.js` (era `app/js/pc-extras.js`, 380 linhas)

```text
Crie js/80-pc-extras.js. Ele é uma parte de logica do app.
No app original ele tinha estas funções/partes: $id, tokenTerm, virouPC, acharTerminalPC, fim, esc, lerPref, gravarPref, toast, decodificar, fotoEmTexto, carregarTesseract, ocr, registrar, tabelaDesempenho, vozNatural, limparTexto, pedacos.
Ele chamava estes endereços: http://127.0.0.1:7790/falar. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 16 — `js/85-ponte-pai.js` (era `app/js/ponte-pai.js`, 28 linhas)

```text
Crie js/85-ponte-pai.js. Ele faz: 🔗 Ponte com quem abriu o AI Studio (Caça-Bug, jurídico…) — 04/12 Fala a mesma "língua" do Meu Chat: avisa {labChatPronto:true} quando abre e recebe {labMsg:{texto, juntar}} para pôr o texto na caixa. Também recebe {aisTexto:'...'}.
No app original ele tinha estas funções/partes: colar, avisar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 17 — `js/90-previa-viva.js` (era `app/js/previa-viva.js`, 128 linhas)

```text
Crie js/90-previa-viva.js. Ele faz: AI Studio — previa-viva.js (11/12-A) · 👁 PRÉVIA QUE RODA PROJETO MODULAR Pega TODOS os arquivos do projeto e monta UMA página que roda sozinha: - CSS (com imagens/fontes de dentro), scripts normais, na ordem do index; - módulos (import/export) que chamam outros módulos — inclusive .ts/.tsx/.jsx;.
No app original ele tinha estas funções/partes: ext, b64, carregarBabel, montar, dirDe, norm, achar, resolver, dataUri, cssCom, modulo, visita, aviso, bin.
Ele chamava estes endereços: dados/x.json. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 18 — `js/91-receitas-guardar.js` (era `app/js/receitas-guardar.js`, 128 linhas)

```text
Crie js/91-receitas-guardar.js. Ele faz: 💾 GUARDAR E PUXAR AS RECEITAS — igual no AI Studio, no Caça-Bug, no Mini SK e no Jurídico (15/12) ☁️ Nuvem: um arquivo só (receitas/minhas-receitas.json) no SEU repositório PRIVADO do GitHub (sk-dados), o mesmo do "☁️ Repositório" dos apps. Qualquer app puxa as mesmas receitas. Mandar e puxar SOMAM: nada some. 📋 Copiar · 📤 Compartilhar · ⬇ Baixar: para quando o celular não deixa baixar.
No app original ele tinha estas funções/partes: cfg, salvarCfg, temToken, esc, enc, dec, limpo, juntar, base, lerNuvem, mandarNuvem, auto, copiarTexto, copiarVelho, baixar, compartilhar, painel, nomeArq.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 19 — `js/92-receitas-leitor.js` (era `app/js/receitas-leitor.js`, 113 linhas)

```text
Crie js/92-receitas-leitor.js. Ele faz: receitas-leitor.js (13/12-A) · 📜 lê receita de QUALQUER jeito que a IA mandar Aceita: o .json do AI Studio · JSON "torto" da Monica/Claude (com ```json, comentários, vírgula sobrando, aspas curvas, {"receitas":[…]}, "script"/ "codigo"/"content" no lugar de "code") · texto com vários ```python ··· ```.
No app original ele tinha estas funções/partes: tipo, nomeDe, consertaJSON, deObjeto, deJSON, anda, deBlocos, ler, limpo, juntar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 20 — `js/93-receitas-prontas.js` (era `app/js/receitas-prontas.js`, 12 linhas)

```text
Crie js/93-receitas-prontas.js. Ele faz: AI Studio — receitas-prontas.js (13/12): as receitas que já vêm dentro.
No app original ele tinha estas funções/partes: escolher, abrir_pasta, garantir, limpar, trecho, data_br, pedir_chave, http, escolher_modelo, perguntar_ia, pegar_projeto, linha_de, padrao, existe, sec, roda.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 21 — `js/94-receitas.js` (era `app/js/receitas.js`, 412 linhas)

```text
Crie js/94-receitas.js. Ele é uma parte de logica do app.
No app original ele tinha estas funções/partes: $id, toast, esc, pausa, ler, gravar, tipoDe, ehJsDePagina, nomeDe, noPC, temTerminal, ehCel, ligado, ligarTerminal, comandoDe, caixaSaida, parar, pythonAqui.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 22 — `js/95-repo-ais.js` (era `app/js/repo-ais.js`, 26 linhas)

```text
Crie js/95-repo-ais.js. Ele faz: AI Studio — repo-ais.js (05/12): ☁️ o repositório do GitHub como banco (SK_REPO). ⬆ manda o backup (conversas, memória, abas de código, ajustes — SEM as chaves); 📋 mostra só a lista; ⬇ traz o que você escolher e junta aqui.
No app original ele tinha estas funções/partes: dia.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 23 — `js/96-rodar-projeto.js` (era `app/js/rodar-projeto.js`, 241 linhas)

```text
Crie js/96-rodar-projeto.js. Ele faz: ▶ Rodar meu projeto · 🧩 Juntar num HTML — AI Studio (04/12) Um lugar só para jogar o código MODULAR (um .zip, vários arquivos ou uma pasta) e: • ▶ SERVIR (abrir rodando, como na Replit): - no PC: os arquivos vão para C:\Mini-SK\NOME e abrem pelo próprio programa (não precisa de Python);.
No app original ele tinha estas funções/partes: toast, pausa, termuxLigado, _pausa, _aviso, _grande, nomeProj, esc, b64u8, ler, cacaBug, doCacaBug, juntar, achar, dataUri, cssCom, servirPC, servirTermux.
Ele chamava estes endereços: kits/servir.py. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 24 — `js/97-saldo-comum.js` (era `app/js/saldo-comum.js`, 98 linhas)

```text
Crie js/97-saldo-comum.js. Ele faz: 💳 SALDO E PREÇO — comum ao AI Studio e ao Meu Chat (05/12) - Você coloca QUANTO DE CRÉDITO pôs em cada IA (ex.: US$ 5 no Claude). - A cada resposta: quanto custou (pelos tokens que a própria IA informa) e QUANTO AINDA RESTA. - 🔄 "Buscar preços de hoje": pega a tabela pública do OpenRouter (sem chave). Se não der, usa a tabela daqui.
No app original ele tinha estas funções/partes: ler, gravar, prov, norm, dolar, geminiPago, preco, registrar, fmt, reais, fmtR, restante, linha, atualizarPrecos, esc, painel, pintar.
Ele chamava estes endereços: https://openrouter.ai/api/v1/models. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 25 — `js/98-sk-repo.js` (era `app/js/sk-repo.js`, 90 linhas)

```text
Crie js/98-sk-repo.js. Ele faz: ☁️ REPOSITÓRIO COMO BANCO — comum aos apps (05/12) Igual ao da Replit: você põe o token do GitHub UMA vez, e: • ⬆ Mandar: guarda uma cópia (backup ou projeto) num repositório PRIVADO seu (sk-dados), numa pasta por app; • 📋 A lista: aparece só o NOME, o tamanho — nada é baixado, nada fica guardado no aparelho;.
No app original ele tinha estas funções/partes: ler, gravar, esc, tam, repoPronto, b64, mandar, listar, trazer, apagar, instalar, painel, pintar, msg, lista.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 26 — `js/98-tela-compacta.js` (era `app/js/tela-compacta.js`, 26 linhas)

```text
Crie js/98-tela-compacta.js. Ele faz: AI Studio — tela-compacta.js (06/12-J) Mais espaço para ver a conversa no celular: - a linha de opções (🌐 Web · 🔊 Ler · 🔀 Proxy · 🌡 criatividade · 📏 tamanho) fica escondida atrás do botão ⚙️ ao lado do ✂️ (toca e aparece; toca de novo e some). Lembra a escolha.
No app original ele tinha estas funções/partes: aberto, aplicar, botao.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 27 — `js/98-terminal-chat.js` (era `app/js/terminal-chat.js`, 72 linhas)

```text
Crie js/98-terminal-chat.js. Ele faz: AI Studio — terminal-chat.js (06/12-I) · ⌨️ TERMINAL NO CHAT (liga e desliga) Ligado: o terminal (Termux no celular / cmd no PC) abre embaixo do chat e cada código de comando que a IA mandar ganha o botão ▶ Rodar no terminal. Depois, ↩ Saída manda o que apareceu no terminal de volta para a caixa do chat.
No app original ele tinha estas funções/partes: $id, toast, ligadoModo, comandos, rodar, enfeitar, aplicar, trocar, botao.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 28 — `js/98-voz-ais.js` (era `app/js/voz-ais.js`, 21 linhas)

```text
Crie js/98-voz-ais.js. Ele faz: AI Studio — voz-ais.js (05/12): liga o 🎙 Conversar por voz (SK_VOZ) neste chat. Usa a IA escolhida aqui, o SEU System prompt, a voz do ⏱ (Francisco/Francisca) e mede o 💳 gasto.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 29 — `js/98-voz-conversa.js` (era `app/js/voz-conversa.js`, 202 linhas)

```text
Crie js/98-voz-conversa.js. Ele faz: 🎙 CONVERSAR POR VOZ — comum ao ⚡ AI Studio e ao 💬 Chat oficial (05/12) Igual ao do jurídico: botão grandão com as ondas; você fala, ela responde FALANDO (a voz natural do app: Francisco/Francisca ou a melhor do aparelho) e volta a escutar sozinha. Só para quando você diz "pode parar", "chega", "tchau" — ou toca em ⏹.
No app original ele tinha estas funções/partes: cfg, gravar, usarGravador, esc, ehCaca, PCx, ACOES, saldoTexto, transcrever, escutar, fim, nivel, mandar, instalar, sistema, mudar, bolha, mini.
Ele chamava estes endereços: https://api.groq.com/openai/v1/audio/transcriptions, https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 30 — `js/98-zip-indice.js` (era `app/js/zip-indice.js`, 50 linhas)

```text
Crie js/98-zip-indice.js. Ele faz: 📑 Índice do zip — AI Studio (04/12) Antes de mandar um projeto .zip para a IA, mostra a lista dos arquivos com o tamanho (em tokens) e você marca só o que precisa. Mandar menos = gastar menos. Também dá para mandar só o índice (a árvore) e pedir os arquivos depois.
No app original ele tinha estas funções/partes: tok, visiveis, total, pintar, fim.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 31 — `js/98-juntar.js` (era `app/kits/juntar.py`, 67 linhas)

```text
Crie js/98-juntar.js. Ele faz: -*- coding: utf-8 -*-.
No app original ele tinha estas funções/partes: juntar, ler, css, img.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 32 — `js/98-organizar.js` (era `app/kits/organizar.py`, 466 linhas)

```text
Crie js/98-organizar.js. Ele faz: -*- coding: utf-8 -*-.
No app original ele tinha estas funções/partes: tipo_de, humano, onde, prioridade, ler_log, gravar_log, dentro, mover, resumo_hash, examinar, separar, arrumar_download, desfazer, revisar_info, apagar_copias, Pagina, log_message, responder.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 33 — `js/98-servir.js` (era `app/kits/servir.py`, 119 linhas)

```text
Crie js/98-servir.js. Ele faz: -*- coding: utf-8 -*-.
No app original ele tinha estas funções/partes: achar_site, porta_da_pasta, abrir_janela, main, Pagina, __init__, send_head, end_headers, log_message.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 34 — `js/98-voz-francisco.js` (era `app/kits/voz-francisco.py`, 134 linhas)

```text
Crie js/98-voz-francisco.js. Ele faz: !/usr/bin/env python3 -*- coding: utf-8 -*-.
No app original ele tinha estas funções/partes: _listar, _falar, Voz, _cabecalhos, do_OPTIONS, _json, _pedido, do_GET, do_POST, _tratar, log_message.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 35 — `js/98-segredos.js` (era `app/lib/segredos.js`, 47 linhas)

```text
Crie js/98-segredos.js. Ele faz: 🛡 SEGREDOS (20/11) — reconhece CHAVES SECRETAS para elas não irem parar no chat, na IA nem na nuvem. Usado pelo Meu Chat e pelo SK Jurídico HTML. - ehSecreta(chave): true se for a chave "service_role", "sb_secret_…", token "sbp_…" etc. (A palavra "service_role" fica ESCONDIDA dentro da chave eyJ…: é preciso abrir a chave para ver.).
No app original ele tinha estas funções/partes: papelJwt, achar, tampar, ehSecreta.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 36 — `js/98-ponte.js` (era `electron/ponte.cjs`, 81 linhas)

```text
Crie js/98-ponte.js. Ele faz: Ponte de arquivos do Mini SK — no PC, o próprio programa liga (no celular, roda no Termux). Leva o projeto da árvore para ~/minisk/NOME e traz de volta o que o terminal criou (dist, arquivos novos…). Só o próprio celular enxerga (127.0.0.1) e só quem tem o código entra.
No app original ele tinha estas funções/partes: nomeProj, dentro, responder, corpo, andar.
O original usava as bibliotecas http, fs, path, os: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 37 — `js/98-terminal.js` (era `electron/terminal.cjs`, 100 linhas)

```text
Crie js/98-terminal.js. Ele faz: Terminal do computador para o Mini SK — fala o mesmo "idioma" do ttyd (o do Termux), então o painel 📱/💻 do Mini SK funciona sem mudar nada. Cada linha que você digita roda como um comando (cmd no Windows). Ctrl+C para o comando que está rodando. "cd" muda de pasta.
No app original ele tinha estas funções/partes: matar, iniciarTerminal, mandar, curto, prompt, trocarLinha, parar, expandir, rodar, tecla.
O original usava as bibliotecas ws, child_process, path, fs, os: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 38 — `js/98-saude.js` (era `electron/saude.cjs`, 159 linhas)

```text
Crie js/98-saude.js. Ele faz: 🩺 Saúde do computador — para o Mini SK para PC. Mostra, em português simples: espaço nos discos, memória, o que está usando as portas, as peças instaladas (Node, npm, Git, Ollama), o tamanho das pastas do Mini SK e o que dá para limpar. Também faz cópia de segurança (backup) dos projetos para outra pasta / HD externo.
No app original ele tinha estas funções/partes: rodar, tamanho, discos, nomesDosProgramas, portas, versao, analisar, apagarConteudo, limpar, backup, fecharPrograma.
O original usava as bibliotecas child_process, os, fs, path: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 39 — `js/98-voz.js` (era `electron/voz.cjs`, 85 linhas)

```text
Crie js/98-voz.js. Ele faz: 🗣 voz.cjs — a voz Francisco GRÁTIS, já DENTRO do programa do PC (não precisa de Python). Liga sozinha junto com o programa, em http://127.0.0.1:7790 — o mesmo endereço do voz-francisco.py, então os apps (Meu Chat, Assistente Jurídico…) usam igualzinho: ⚙️ → Voz → 🗣 Francisco. Usa a voz do Microsoft Edge (pacote msedge-tts). Precisa de internet. Só aceita pedidos deste PC.
No app original ele tinha estas funções/partes: umAudio, falar, vozes, cabecalhos, json, ligar.
O original usava as bibliotecas http, msedge-tts: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 40 — `js/98-preload-nav.js` (era `electron/preload-nav.cjs`, 4 linhas)

```text
Crie js/98-preload-nav.js. Ele faz: 🌐 o Navegador do Mini SK só pode pedir uma coisa ao programa: abrir a página no navegador do Windows.
O original usava as bibliotecas electron: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 41 — `js/98-preload.js` (era `electron/preload.cjs`, 6 linhas)

```text
Crie js/98-preload.js. Ele faz: Conta para o Mini SK que ele está no PC (terminal e ponte já ligados pelo programa).
No app original ele tinha estas funções/partes: arg.
O original usava as bibliotecas electron: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 42 — `js/98-app.js` (era `app/index.html`, 1950 linhas)

```text
Crie js/98-app.js. Ele faz: AI Studio PC — Título.
No app original ele tinha estas funções/partes: est, uid, isMobile, escapeHtml, copyText, activeConv, MODULE_Storage, pacote, idb, salvarIdb, lerIdb, marcarSalvo, save, carregarIdb, saveSoon, load, aplicar, normMemory.
Ele usa o que já foi criado em: js/98-segredos.js, js/80-pc-extras.js, js/75-pc-acoes.js, js/98-zip-indice.js, js/85-ponte-pai.js, js/15-baixar-seguro.js, js/90-previa-viva.js, js/96-rodar-projeto.js, js/35-editor-projeto.js, js/45-github-projeto.js, js/30-economico.js, js/97-saldo-comum.js, js/65-pacotes.js, js/98-voz-conversa.js, js/98-voz-ais.js, js/98-sk-repo.js, js/95-repo-ais.js, js/25-conversa-celular.js, js/70-partes-juntar.js, js/20-celular-firme.js, js/98-terminal-chat.js, js/93-receitas-prontas.js, js/92-receitas-leitor.js, js/91-receitas-guardar.js, js/94-receitas.js, js/40-ferramentas-extras.js, js/50-juridico-motor.js, js/60-modo-juridico.js, js/98-tela-compacta.js, js/55-kits-terminal.js, js/10-ais-tudo.js (pelo APP).
Ele chamava estes endereços: https://api.anthropic.com/v1/messages, http://127.0.0.1:, https://corsproxy.io/?, https://api.anthropic.com/v1/models?limit=100, https://google.serper.dev/search. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 43 — `js/98-navegador.js` (era `electron/navegador.html`, 69 linhas)

```text
Crie js/98-navegador.js. Ele faz: 🌐 Navegador — Mini SK.
No app original ele tinha estas funções/partes: historico, guardar, arrumar, botoes.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 44 — `js/99-app.js` e conferir

```text
Crie js/99-app.js: ele olha APP.modulos e monta o menu/abas com um botão para cada módulo. Depois, me mande o index.html atualizado com todos os <script src="js/…"> na ordem certa: js/00-core.js, js/10-ais-tudo.js, js/15-baixar-seguro.js, js/20-celular-firme.js, js/25-conversa-celular.js, js/30-economico.js, js/35-editor-projeto.js, js/40-ferramentas-extras.js, js/45-github-projeto.js, js/50-juridico-motor.js, js/55-kits-terminal.js, js/60-modo-juridico.js, js/65-pacotes.js, js/70-partes-juntar.js, js/75-pc-acoes.js, js/80-pc-extras.js, js/85-ponte-pai.js, js/90-previa-viva.js, js/91-receitas-guardar.js, js/92-receitas-leitor.js, js/93-receitas-prontas.js, js/94-receitas.js, js/95-repo-ais.js, js/96-rodar-projeto.js, js/97-saldo-comum.js, js/98-sk-repo.js, js/98-tela-compacta.js, js/98-terminal-chat.js, js/98-voz-ais.js, js/98-voz-conversa.js, js/98-zip-indice.js, js/98-juntar.js, js/98-organizar.js, js/98-servir.js, js/98-voz-francisco.js, js/98-segredos.js, js/98-ponte.js, js/98-terminal.js, js/98-saude.js, js/98-voz.js, js/98-preload-nav.js, js/98-preload.js, js/98-app.js, js/98-navegador.js, js/99-app.js.
```

## 5. Conferir no final

- [ ] Abrir o index.html na prévia: aparece a tela sem erro (▤ console vazio)?
- [ ] Cada botão abre a sua parte?
- [ ] Fechar e abrir de novo: os dados continuam?
- [ ] Nada com "replit", "REPL_", "@workspace" no código (🏗️ Preparar confere).
- [ ] 📱 PWA → deixar instalável; 📦 APK ou 🖥️ .exe.
