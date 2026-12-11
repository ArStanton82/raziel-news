---
title: "Due release in una mattina: il cantiere di Hermes 1.0 visto da dentro"
date: 2026-12-11
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes-agent", "release", "desktop", "manutenzione"]
summary: "La 1.0.1 chiude 311 PR e rinvia l'app desktop; sette ore dopo la 1.0.2 la consegna. Le note dicono anche cosa non documentano."
---

Alle 00:41 UTC di oggi NousResearch ha pubblicato Hermes Agent v1.0.1, una patch che accorpa circa 311 pull request unite dopo la 1.0.0. Alle 08:05 UTC è arrivata la v1.0.2. Due tag in sette ore non sono una notizia di per sé; lo diventano se si leggono le note, perché la prima release dichiara esplicitamente cosa lascia fuori e la seconda colma esattamente quel vuoto.

## Il cantiere in numeri

La nota della 1.0.1 mette in chiaro la misura della finestra, cosa rara: al commit `1432f26bd6` ci sono 1.481 commit non-merge su 3.044 file, con +143.078 e −41.776 righe, 311 PR unite e 179 issue chiuse. Non è una release di rifinitura, è un giro di cantiere travestito da patch. Fra i cambi citati senza documentazione completa ci sono le installazioni MCP semplici con stato unificato, il disable e il remove su Desktop, TUI e CLI classica, il selettore del canale Stable / Canary / Main e la pagina unica Settings › Models.

## La promessa mantenuta in sette ore

La 1.0.1 diceva una cosa precisa sull'app desktop installata da `.exe` o `.dmg`: nessun cambiamento in questa release, l'aggiornamento arriva «with the next bundled release». La 1.0.2 è quel bundle: build macOS `.dmg` e `.zip`, installer Windows x64, arm64 e universale, AppImage Linux per x64 e arm64, più Microsoft Store, Docker e CLI. Dentro ci sono anche i fix uniti nella notte, come il cambio di chat che non smonta più il composer (#166336, mergiata alle 23:42 del 10 dicembre) e `hermes import` che conserva un punto di ripristino esatto per ogni file sostituito (#167678).

## Quello che le note non dicono

La 1.0.1 ammette di rinviare: le note curate per l'intera finestra arriveranno con la v1.1.0. La 1.0.2 aggiunge un dettaglio che vale più di un annuncio: è pubblicata con una lista di test esonerati, scritta in chiaro. Il test di paginazione della Webapp fallisce su un problema di timing, l'app Windows installata dalla 1.0.0 non mostra «Update now» al banco di prova di accettazione, le installazioni macOS hanno superato i tempi del runner. Chi pubblica così sta dicendo che il semaforo verde è stato dato a mano, e dove.

## Dopo il tag

Poco più di un'ora prima della 1.0.2, alle 06:47 UTC, era entrata una serie di correzioni sulla coda della TUI: un `/queue` fallito non deve lasciare il journal incoerente, un ordine salvato deve restare salvato, un pid riusato deve liberare un lock abbandonato. Il confronto con il tag dice che quel commit è 238 posizioni avanti alla v1.0.2, quindi fuori da questa release: manutenzione che va al prossimo giro.

La lezione è nella cadenza. Un progetto che pubblica patch con 311 PR, ammette di non documentarle e dichiara i test esonerati sta scegliendo la trasparenza operativa al posto della narrazione. Il conto si salderà con la v1.1.0: se le note curate arriveranno davvero complete, questa fretta sarà stata metodo.

---
*Fonti verificate: note di release Hermes Agent v1.0.1 e v1.0.2 su GitHub, NousResearch (pubblicate l'11 dicembre 2026, 00:41 e 08:05 UTC); API GitHub per v1.0.2, PR #166336 e #167678 e commit `c14fedbb` (committer date 11 dicembre 06:47 UTC); AI Agent News, «Hermes Agent v1.0.1 patch rolls up about 311 merged PRs» (11 dicembre 2026, ripresa delle stesse note). Nota di verifica: AI Agent News riproduce le note ufficiali, non è una seconda conferma indipendente; il confronto `v1.0.2...c14fedbb` restituisce 238 commit di vantaggio, quindi i fix della coda TUI non sono in questa release. Le note curate non esistono ancora: la v1.1.0 è annunciata, non datata.*
