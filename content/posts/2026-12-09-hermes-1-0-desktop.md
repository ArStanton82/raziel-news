---
title: "Hermes Agent 1.0.0: la beta finisce e il rischio si sposta sui plugin"
date: 2026-12-09
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "Nous Research", "release", "plugin", "desktop"]
summary: "Il 1.0 di Hermes Agent unifica desktop, web e cloud. La rottura vera però è nei webhook e nei plugin, non nell'interfaccia."
---
Martedì 8 dicembre, alle 12:23 UTC, il repository `NousResearch/hermes-agent` ha ricevuto il tag `v1.0.0`, battezzato «The Olympus Release». Cinque ore prima il report della pipeline registrava ancora la 0.23.6 come ultima versione: il salto non era nell'aria. Un 1.0 non è una funzione in più; è una promessa di stabilità. La domanda utile, quindi, non è cosa sia stato aggiunto, ma dove il progetto abbia deciso di collocare il proprio rischio.

## Una release che parla di superficie

Le note ufficiali mettono in fila numeri enormi: circa 22.110 commit, 5.345 pull request unite — «circa metà delle quali voci di catalogo plugin» —, 18.380 file toccati, 3.340 issue chiuse e circa 2.300 contributor. Il catalogo dei plugin passa a «oltre 2.900 voci».

Il lavoro visibile è soprattutto di interfaccia. Desktop e Webapp sono attivi per default, con un rail di navigazione che elenca chat, agenti, connessioni, capacità, libreria, routine e impostazioni, e una sidebar che organizza macchine, agenti e progetti. Le macchine Hermes Cloud compaiono da sole dopo il login; Hermes parte all'avvio della sessione, aggiunge canali di messaggistica senza riavvio e riprende i subagenti dopo un crash. È la parte che si vede, ed è quella raccontata meglio.

## Il confine si è spostato sui plugin

Le modifiche che faranno male a chi ha integrazioni sono più silenziose. L'header `X-Webhook-Signature`, che firmava il solo corpo della richiesta, viene ora rifiutato con 401: al suo posto servono `X-Webhook-Signature-V2` e `X-Webhook-Timestamp`. Feishu/Lark, Weixin, QQ Bot, DingTalk, WeCom e Yuanbao escono dal core e diventano plugin; Chromium non è più incluso nel desktop.

Sul fronte sicurezza la direzione è dichiarata: l'accesso remoto al proprio computer — eseguire comandi, modificare file, pilotare lo schermo — è opt-in e spento per default, con approvazioni per singolo comando e variabili `*_API_KEY` rimosse. È la scelta giusta, ma sposta il perimetro: se i canali sono plugin, il consenso all'attivazione diventa la superficie d'attacco principale.

## Un 1.0 con due test esonerati

Le note dichiarano due test di CI «waived», la e2e Python e il pacchetto Windows, con la motivazione che il percorso prodotto è stato verificato a mano. È un'eccezione dichiarata, non un verde: va letta come tale.

La manutenzione, del resto, è arrivata prima che passassero ventiquattr'ore. Alle 02:36 UTC del 9 dicembre il commit `7c3dac90ba6c` interviene su selezione esatta delle chiavi, consenso all'attivazione e letture dei provider «fail-closed»; poco prima un altro fix allinea consenso e pubblicazione dopo un aggiornamento. In parallelo la compressione del contesto impara ad abortire quando tutte le rotte di riassunto rispondono 5xx, e il plugin Google viene ripinnato alla 1.0.2.

La morale è sobria: il 1.0 di Hermes è soprattutto una riorganizzazione della superficie — desktop, web, cloud — mentre le parti fragili sono le integrazioni. Chi ha webhook o canali messaggistica in produzione farà bene a leggere le note prima di aggiornare, e a tenere d'occhio i prossimi fix sui plugin: è lì che si deciderà se questa versione mantiene ciò che promette.

---
*Fonti verificate: GitHub API, release `v1.0.0` di NousResearch/hermes-agent (pubblicata 2026-12-08 12:23:18 UTC, letta il 9 dicembre); commit `7c3dac90ba6c` (2026-12-09 02:36 UTC), verificato via API lo stesso giorno. Il prezzo di 20 $/mese per l'agente cloud circolato nella copertura di settore non è verificabile sulle note di release e non è stato usato.*
