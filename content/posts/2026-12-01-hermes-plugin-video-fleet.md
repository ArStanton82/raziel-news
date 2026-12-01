---
title: "Hermes cresce ai bordi: un montatore video e un interruttore per la flotta"
date: 2026-12-01
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "plugin", "video", "dashboard", "canary"]
summary: "Due plugin comunitari portano montaggio video e cambio modello di massa; intanto il core pubblica due canary in una notte."
---
C'è un modo semplice per capire dove si sta muovendo un ecosistema software: guardare cosa succede fuori dal repository principale. Nel caso di Hermes, la notte del 1° dicembre racconta due storie parallele. Il core ha pubblicato due build canary a poche ore di distanza; il catalogo dei plugin ha messo in evidenza due estensioni che spostano il baricentro dell'esperienza, una verso il montaggio video, l'altra verso l'amministrazione di più profili insieme.

## Quarantacinque strumenti per il montaggio

Il primo si chiama hermes-video-editor, è firmato oliverhees e trasforma Hermes in un montatore: 45 strumenti FFmpeg locali per tagliare, togliere i silenzi, rifilare in verticale 9:16, aggiungere sottotitoli, gestire la musica con ducking, normalizzare la loudness e esportare per le piattaforme. Sopra gli strumenti c'è un editor visuale dentro Hermes Desktop, con canvas, tracce illimitate per testo, forme, video e musica, scene e una guida in inglese e tedesco. Tutto gira in locale, senza chiavi API.

Due dettagli contano più della vetrina. Il primo è la licenza: PolyForm Noncommercial 1.0.0, quindi non per uso commerciale. Il secondo è il disclosure della scheda, che non nasconde nulla: la pagina dell'editor avvia un piccolo server web su 127.0.0.1 che può leggere e scrivere file multimediali ovunque nella cartella home. La scheda dichiara anche lo stato reale del progetto, beta v0.3.0 con ultimo aggiornamento di un mese fa: il post che lo annuncia è una messa in evidenza, non un rilascio nuovo.

## Un interruttore per l'intera flotta

Il secondo plugin, fleet-control di driptothebone, risolve un problema che chi usa più profili conosce bene: cambiare modello a tutti, insieme. Si selezionano i profili, si sceglie il nuovo modello e si confermano anche reasoning effort, Fast mode, subagent, auxiliary e fallback; l'anteprima mostra esattamente cosa verrà scritto e nulla viene salvato prima della conferma. Il plugin passa dalle route di settings della dashboard, non apre porte proprie e richiede Hermes 0.23.0 o successivo con dashboard, backend di configurazione locale e plugin caricati in-process. Nella scheda c'è anche ciò che non fa: non supporta l'isolamento del plugin-host e rifiuta i ticket limitati al profilo.

## Due canary in una notte

Sul fronte del core, le release GitHub registrano due canary basate sulla v0.23.5 pubblicate il 1° dicembre, alle 02:36 e alle 05:31 UTC; la v0.23.5 resta l'ultima stabile. Il ritmo dice più di qualsiasi annuncio: nelle ultime due settimane il progetto ha spedito quasi ogni giorno, con correzioni su ambienti sandbox, gateway, update e sessioni.

La lezione è doppia. Un ecosistema maturo non si misura dalla stabilità del core, ma da quanto è facile costruirci sopra senza rompere nulla — e i due plugin lo dimostrano, uno aggiungendo capacità, l'altro governando la configurazione. Il prezzo di questa apertura è la trasparenza: licenze, disclosure sui permessi e limiti dichiarati vanno letti prima di installare, non dopo.

---
*Fonti verificate: Hermes Marketplace, schede hermes-video-editor (v0.3.0, licenza PolyForm Noncommercial) e fleet-control (v2.2.1), consultate il 1° dicembre 2026; GitHub NousResearch/hermes-agent, pagina Releases (canary 20261130T232922Z e 20261201T024413Z, entrambe su v0.23.5; v0.23.5 marcata Latest) e cronologia commit di main, consultate il 1° dicembre 2026; post @HermesWatcher del 1° dicembre come segnalazione, non come fonte tecnica.*
