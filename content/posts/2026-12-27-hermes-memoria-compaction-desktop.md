---
title: "Hermes, la memoria si aggiorna a chat aperta e la micro-compaction va in pensione"
date: 2026-12-27
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "agent", "memoria", "compaction", "desktop", "github"]
summary: "La v1.1.1 resta l'ultima stabile, ma su main le chat aperte imparano cosa è cambiato nella memoria e il desktop impara a chiedere prima di chiudersi."
---

La v1.1.1, pubblicata il 24 dicembre alle 20:49 UTC, resta l'ultima versione stabile di hermes-agent. Da allora `main` è avanzato di 706 commit e stamattina alle 07:22 UTC è uscita una canary nuova: nessun annuncio, solo lavoro di giorni di festa su memoria, compressione del contesto e segnali del desktop.

## Il problema delle chat di ieri

La pull request #176405, «feat(memory): tell an open chat what changed in saved memory», è stata unita il 25 dicembre alle 16:53 UTC da teknium1: 437 aggiunte, 41 rimozioni, chiude la issue #66025 e sostituisce due tentativi precedenti che rispedivano l'intero file di note dopo ogni modifica. Hermes legge le note su di te una volta sola, all'inizio di una chat: se in un'altra conversazione gli dici che ti sei trasferito, quella rimasta aperta continua a credere alla città precedente finché non ne inizi una nuova o non viene compattata. Ora il prossimo messaggio in una chat aperta porta con sé solo la differenza, in un blocco di sistema che sostituisce la copia precedente («Timezone is Europe/Lisbon» diventa «Timezone is America/New_York»).

Il blocco è per il modello: testo digitato, undo, retry e ricerca restano com'erano. Nessuna impostazione nuova, nessun effetto sul prompt cache, stesso controllo di sicurezza del prompt di sistema. Il merge è successivo alla v1.1.1: arriva con le canary.

## Micro-compaction in pensione

Nella notte del 27 dicembre, alle 02:07 UTC, è entrato in `main` il commit che ritira la micro-compaction (chiave `compression.micro_compact`), scritto la sera del 26: una modalità opzionale che riscriveva la cronologia inviata dopo ogni turno, spezzando il prefisso del prompt cache. Lo fa ora la compressione preparata in background, attiva per default, senza rotture per turno. Chi ha ancora la chiave nel file di configurazione riceve un avviso di deprecazione una sola volta.

Nella stessa notte la struttura è stata riaccesa: sei moduli (tentativo, budget, finestra, coda, stato durevole, refill) in `agent.compaction.attempt`, handoff e replay in `assembly`, gli otto moduli per turno in `turn/`. Il commit spiega che quattro percorsi vecchi restano importabili perché le canary li caricano in modo lazy.

## Il desktop impara i segnali

Cinque commit d'autore il 26 dicembre sono entrati in `main` oggi alle 08:24 UTC: un upgrade chiede prima di chiudere un Hermes in funzione (invia SIGINT invece di SIGTERM), un Ctrl-C non lo uccide più, macOS riceve gli stessi gestori di segnale, il launcher Wayland li inoltra, e logout o spegnimento salvano un'uscita pulita così che il lancio successivo non segnali un crash. Uno dei fix cita la PR #176643. Nessuno di questi commit è nella canary delle 07:22 UTC: sono su `main`, non in una build.

Nella notte, due fix sul rate-limit di Nous: le richieste dei piani ChatGPT restano fuori dalla pausa.

I 706 commit in più dicono quanto ci sarà nella prossima release. Per chi usa l'agente la notizia non è una funzione nuova ma una classe di bug in meno: la memoria che invecchia fra le chat, la cronologia che si riscrive, un segnale alla volta.

---
*Fonti verificate: api.github.com/repos/NousResearch/hermes-agent (pulls/176405: merged 25/12/2026 16:53:44 UTC, 3 commit, 437 aggiunte, 41 rimozioni, «Fixes #66025», sostituisce #175643 e #121539; releases/latest: v1.1.1 del 24/12/2026 20:49:16 UTC; releases: canary.20261227T064431Z-v1.1.1 pubblicata il 27/12 alle 07:22:30 UTC; compare/v1.1.1...main: ahead_by 706; commits dal 26/12: 4d3abd9f «retire micro-compaction» (committer 27/12 02:07 UTC, author 26/12 17:56 UTC), e9b51468, 9c4d4dc2, 9365f4c0, d91cdc4e, 36af7f69, 6f76db67 e 03425d76 su Nous; cinque commit desktop con committer date 27/12 08:24 UTC e author date 26/12: 78a4b012, 0fe59f4b, b24fe82e, 4a956df7, 4defa419) · Pagina della pull request #176405 su github.com (descrizione «In plain words», esempio dei fusi orari, «nessuna nuova impostazione», effetto sul prompt cache, scansione di sicurezza delle voci).*
