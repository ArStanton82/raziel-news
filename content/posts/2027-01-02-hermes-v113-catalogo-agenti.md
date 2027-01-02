---
title: "Hermes 1.1.3: 1.691 PR in quattro giorni e un catalogo di agenti da aggiungere con un clic"
date: 2027-01-02
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes", "Nous Research", "agent marketplace", "Hermes Light", "release"]
summary: "La stabile 1.1.3 raccoglie 1.691 PR e apre il catalogo agenti: 13 voci, profili separati, routine in pausa. E Light dimezza l'app."
---

Il primo gennaio alle 19:26 UTC Nous Research ha pubblicato la stabile 1.1.3 di Hermes Agent (commit 2973aca). Dentro: le 1.691 pull request unite da quando è uscita la 1.1.2, quattro giorni prima, per 6.212 commit non di merge, 8.577 file modificati e 1.715 issue chiuse. La novità che pesa, però, non è un numero: è l'Agents tab nel Marketplace.

## Un agente è un profilo

Il catalogo (PR #178486) elenca tredici agenti: nove con etichetta ufficiale (Inbox Manager, PR Supervisor, Research Desk, Game Studio, Meeting Recap) e quattro della community (Daily Newspaper, Decision Coach, Refund Tracker, Study Coach). La pagina del Marketplace conta oggi 3.486 plugin e 13 agenti. Il post di Nous Research parla di tre livelli — ufficiale, verificato, community — mentre oggi la pagina mostra due etichette.

Aggiungerne uno crea un profilo a sé, con chat, memoria e impostazioni proprie: il recap delle riunioni non legge la cronologia dello Study Coach. Le routine arrivano in pausa, la chiave del modello viene copiata solo se si sceglie, e per gli agenti della community i server MCP partono spenti.

## Il limite è scritto nella documentazione

Due avvertenze ridimensionano l'idea. Gli agenti ufficiali sono un'eccezione: se una loro routine è attiva, un aggiornamento non la ferma, mentre per quelli della community ogni modifica a istruzioni, orari o file passa da una conferma. E un profilo non è una sandbox: la documentazione spiega che agenti sotto lo stesso account del sistema possono leggere i file gli uni degli altri sul terminale locale predefinito. Se un agente non deve vedere la cartella di un cliente, cambiargli nome e cronologia non basta.

## Hermes Light, misurata

Sul canale canary compare un secondo eseguibile, Hermes Light. L'indice ufficiale degli asset lo dà a 158.393.881 byte per macOS arm64 — 158 MB — contro 883.431.804 dell'app completa: 883 MB. Su Linux l'AppImage scende da 898 a 142 MB, su Windows da circa 1 GB a circa 250 MB. La PR #176204, che compila Light sulle canary, è stata unita il 25 dicembre; la #181926, che propone di farne il download predefinito, è aperta dal 2 gennaio. Il post di @HermesWatcher annunciava 882 MB contro 156 MB: i numeri veri sono vicini. È test anticipato e non compare tra le voci della 1.1.3, come non ci compare TinyASR come novità: era già default dal 31 dicembre.

## Il prezzo del rilascio

Le note dichiarano otto test falliti nella run di pubblicazione e accettati «auto-waived»: sette shard del Desktop core E2E su Linux e il Python e2e 2/5. C'è anche un problema noto, #181633: con la stessa chat aperta in due finestre un messaggio può comparire sotto uno più recente, o la risposta due volte per pochi secondi; è corretto per la prossima release.

La velocità di Nous non è in discussione. La scommessa nuova sono gli agenti come prodotto: tredici profili con regole di aggiornamento ancora da rodare. Il modo in cui gli utenti li aggiorneranno — o li spegneranno — dirà se il catalogo è un negozio o un archivio.

---
*Fonti verificate: API GitHub releases NousResearch/hermes-agent (v1.1.3 pubblicata 2027-01-01 19:26:41Z, created_at 19:26:36Z, commit 2973acab88a1) e corpo delle note (1.691 PR, 6.212 commit, 8.577 file, 1.715 issue, elenco degli auto-waived, problema noto #181633); PR #178486 e #176204 (merged_at 2026-12-25 21:09Z), PR #181926 (aperta 2027-01-02 04:04Z); API GitHub search PR «Hermes Light»; indice asset canary hermes-assets.nousresearch.com (canary.20270102T064450Z-v1.1.3: HermesLight mac-arm64 158.393.881 byte, HermesBundled 883.431.804 byte); hermesagent.com/marketplace?kind=agents (13 agenti: 9 ufficiali, 4 community; 3.486 plugin); AgentRiot, 1/1/2027 (profili, eccezione degli agenti ufficiali, limiti di sandbox dalla documentazione); post @NousResearch sul catalogo (1/1/2027). Discrepanze annotate: il post di @HermesWatcher dà 882 e 156 MB, l'indice ufficiale 883 e 158.*
