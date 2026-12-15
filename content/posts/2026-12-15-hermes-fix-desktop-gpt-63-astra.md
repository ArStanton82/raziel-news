---
title: "Hermes accelera sotto traccia: fix desktop e nuovi modelli in rampa"
date: 2026-12-15
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "NousResearch", "Quick Entry", "GPT-6.3 Astra", "DeepSeek Flash v4.1"]
summary: "Otto commit per blindare Quick Entry su X11 e account multipli, mentre il Portal accoglie GPT-6.3 Astra e DeepSeek Flash v4.1: la v1.0.4 regge, la v1.1.0 si prepara."
---

Hermes non rilascia, costruisce. Il 15 dicembre il repository principale di NousResearch registra un cluster di push intenso — oltre otto commit in 24 ore — senza nuovo tag stabile dopo la v1.0.4 del 13 dicembre: sono le rifiniture desktop che anticipano la v1.1.0.

## Quick Entry, X11 e l'owner che non deve bloccarsi

Il cuore del lavoro è la finestra Quick Entry. I merge del 15 dicembre portano feat/out-local13-attach-the-open-note e feat/out-ux27-name-an-app-and-account, accompagnati da quattro fix mirati: mantenere non-retryable i forward di owner non confermati, offrire "Try again" invece di un loading infinito quando la prima lettura dell'account fallisce, scartare le capture senza un frame X11 distinto e far attendere il disconnect finché gli account noti non sono censiti, con banner che nominano gli account per id.

Dettagli minuti, impatto concreto: su Linux/X11 una capture senza frame isolato può far finire uno screenshot nel posto sbagliato, un owner non confermato che resta retryable genera loop, un account scollegato troppo presto lascia ticket orfani. La sequenza, visibile su GitHub come commit tra le 04:41 e le 05:33 UTC, dice che il team sta chiudendo le race condition del multi-account proprio dove l'utente le percepisce — nella scorciatoia rapida — e non nel core dell'agente.

## GPT-6.3 Astra vede e ascolta, DeepSeek Flash accelera

Parallelamente il catalogo modelli si allarga. Il Portal di Nous elenca dal 14 dicembre DeepSeek V4.1 Flash 1214 a 0,02/0,20 dollari per milione di token, affiancato alla snapshot 1017, e dal 11 dicembre OpenAI GPT-6.3 Astra a 8,00/40,00 dollari. Teknium annuncia che entrambi sono ora selezionabili in Hermes Agent via Nous e OpenRouter: per DeepSeek la PR #169870 aggiunge lo slug curated con context da oltre un milione di token e verifica live via hermes chat, per Astra l'integrazione porta nativamente audio e video come input.

Astra non è un rebrand: OpenAI la presenta come flagship per coding e visual design, con comprensione nativa di tono, suoni di fondo e movimento tra frame, senza passare da trascrizione intermedia. Hermes ne eredita la capacità — invii un video o un audio e il modello ragiona su ciò che vede e sente — ma serve la v1.0.4 per abilitarla, come ricordato nell'annuncio del 14 dicembre.

## Temi e disegno in chat: la rifinitura che non è cosmetica

Due post di HermesWatcher del 15 dicembre mostrano l'altra faccia dello stesso lavoro: temi costruibili a richiesta con reazione del background al mouse, e rendering di disegni direttamente in chat invece di muri di testo. Views contenute (590 e 35), ma il video di tre temi diversi sullo stesso agente rende l'idea: il plugin dei temi non è un preset, è un builder.

Nel complesso, il 15 dicembre non va raccontato come "nuova release": la Latest resta la v1.0.4, le canary precedenti sono 20261214T150348Z e 20261213T065224Z. Va raccontato come consolidamento. Otto fix desktop, due flagship model e una finitura creativa nello stesso giorno dicono che la pipeline non sta inseguendo annunci, sta chiudendo il giro prima del salto di versione.

---
*Fonti verificate: GitHub NousResearch/hermes-agent commits 15/12/2026 04:41-05:33 UTC (fix Quick Entry, X11, owner) e PR #170125, #169870; GitHub releases Latest v1.0.4 del 13/12/2026; portal.nousresearch.com/models (DeepSeek V4.1 Flash 1214 dal 14/12, GPT-6.3 Astra dall'11/12, prezzi verificati 15/12); openai.com/index/introducing-gpt-6-3-astra e help.openai.com ChatGPT release notes 11/12/2026 (capacità video/audio); X @Teknium 14/12/2026 e @HermesWatcher 15/12/2026 — consultate il 15/12/2026. Nota: nessun nuovo tag stabile il 15/12, attività su main in attesa di v1.1.0.*
