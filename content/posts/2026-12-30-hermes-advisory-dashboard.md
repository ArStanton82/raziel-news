---
title: "Cinque falle in trentasei minuti: la notte degli advisory di Hermes"
date: 2026-12-30
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "sicurezza", "dashboard", "kanban", "plugin"]
summary: "Cinque advisory di sicurezza pubblicati in mezz'ora fra il 29 e il 30 dicembre: la più grave riguarda il dashboard, tutte sono già chiuse."
---
Fra le 23:46 UTC del 29 dicembre e le 00:23 del 30 GitHub ha pubblicato cinque advisory di sicurezza del repository hermes-agent. Non è un attacco in corso né una coincidenza: è una coda di pubblicazioni che arriva tutta insieme. Ma la più grave delle cinque merita comunque una sera di lettura.

## Il link che scriveva nel terminale

GHSA-hg2m-hp4w-q3cf, gravità alta 8,8, CVE-2026-153027: il parametro `learn` di `/chat?learn=<testo>` scriveva `"/learn " + payload` nella PTY attiva 800 millisecondi dopo l'apertura del WebSocket, senza controllo di origine né conferma dell'utente. Con un link costruito ad arte, spiega l'advisory, si potevano cancellare il prefisso `/learn` con caratteri di controllo e far partire un comando `!` di shell sul host, senza passare dal modello e senza richiesta di approvazione. Un clic. La falla esisteva dalla 0.18.0 alla 0.23.3 ed è stata corretta nella 0.23.4 del 24 novembre (PR #158083), segnalata da @unsupportedpastels.

## Le altre quattro, più discrete

La seconda (GHSA-48fj-w457-wgp8, 7,0) riguarda il worker Kanban: con un workspace di tipo `dir:` il repository del task può far eseguire il proprio `hermes_bootstrap.py` al dispatch; corretta nella 1.0.0. La terza (GHSA-2x44-5wj9-476c, 7,0) tocca `hermes sessions recover --allow-partial`, che passava l'output di `sqlite3 .recover` a una seconda shell sqlite non vincolata: corretta nella 1.1.0. Le ultime due, a 6,7, sono di isolamento dei plugin — un plugin model-provider che si dichiara `in_process` sotto `plugins.isolation: host` (corretta nella 1.0.1) e il nome riservato `model-providers` che aggirava il blocco di attivazione (corretta nella 0.23.4).

## Tutte chiuse, nessuna sulla versione corrente

Nessuna delle cinque tocca la versione stabile corrente, la 1.1.2 del 28 dicembre. L'API GitHub non compila `first_patched_version`, ma indica le `patched_versions` e tutte cadono fra la 0.23.4 e la 1.1.0; la nota di rilascio della 0.23.4 elencava già il difetto del dashboard. Il repository arriva così a nove advisory in archivio, cinque dei quali usciti in questa finestra. Nella notte, alle 06:47 UTC del 30, è stato tagliato un nuovo canary (canary.20261230T064714Z-v1.1.2, pubblicato alle 07:24): dopo la fotografia del report.

## Intanto, sul lato prodotto

Restano aperte, e non ancora unite a main, le due PR del 25 dicembre per il monitoraggio di Gmail, Calendar e Slack (#176468 e #176485): il comando `hermes connectors watch gmail on` e un interruttore nella pagina Connections, spenti di default. Sempre da un account di terze parti arriva la nota su Hermes Mobile 1.0.1 e la possibilità di usare l'abbonamento ChatGPT dalla app: la pagina ufficiale elenca ChatGPT fra i provider, ma non c'è una nota di rilascio che confermi quale versione abbia introdotto il cambio.

La lezione delle cinque falle non è che l'agente sia fragile, ma che la superficie di attacco si allarga con le comodità: una dashboard che accetta testo da un link, un workspace che si fida del proprio repository, un plugin che si dichiara da solo. Tutto già chiuso, per chi ha aggiornato. Per gli altri, l'advisory è arrivato stanotte.

---
*Fonti verificate: GitHub Security Advisories NousResearch/hermes-agent (API REST, 30 dic 2026: cinque GHSA fra 23:46:43Z del 29/12 e 00:23:16Z del 30/12, `patched_versions` 0.23.4 / 1.0.0 / 1.1.0 / 1.0.1); note di rilascio Hermes v0.23.4 (24 nov 2026) e API releases (v1.1.2 del 28/12, canary del 30/12 creata alle 06:47:15Z); HOL Blog, 30 dic 2026 (CVE-2026-153027); API GitHub PR #176468 e #176485 (open, create il 25/12); hermesagent.com/mobile. Discrepanze annotate: il report indicava come ultima canary quella del 29/12, ma alle 06:47 UTC del 30 ne è stata tagliata una nuova; l'affermazione sulla versione 1.0.1 della app mobile non è confermata da note di rilascio.*
