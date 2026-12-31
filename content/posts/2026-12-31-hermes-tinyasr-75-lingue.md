---
title: "Hermes impara a riconoscere la lingua: TinyASR prende il posto di Whisper"
date: 2026-12-31
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "voce", "tinyasr", "speech-to-text", "whisper"]
summary: "Il riconoscimento vocale locale di Hermes passa a TinyASR: 75 lingue, 40 MB al posto di 237, e il default cambia per tutti senza chiederlo."
---
Alle 00:52 UTC di oggi teknium1 ha unito a main la PR #180057, «local transcription runs TinyASR by default: 75 languages, a sixth of the download». Chiude il lavoro dell'issue #179809: al primo avvio dopo l'aggiornamento la trascrizione vocale è già un'altra cosa.

## I numeri, comprese le righe che non convincono

La tabella nella descrizione della PR confronta Whisper `base`, il vecchio default, con TinyASR su 20 clip per set e un core CPU. Primo download con motore: 237 MB contro 40. Memoria di picco: 0,4 GB contro 0,1. Un clip di 11 secondi: 2,2 secondi di attesa contro 0,24. Tasso d'errore in inglese: 10,2% contro 5,2%; media di 18 lingue: 28,7% contro 7,7%. Due righe vanno in senso opposto: sulle registrazioni di riunioni Whisper fa meglio (16,0% contro 17,4%), e non è il modello locale più accurato — Parakeet v3 e Cohere Nano fanno meglio ma coprono 25 e 14 lingue con 689 e 353 MB. Prima, su macOS Intel e Windows ARM, un motore vocale non si poteva installare.

## Un modello di Telegram, un binario di casa

TinyASR è il modello che Telegram ha pubblicato su Hugging Face il 17 dicembre: 38 pacchetti quantizzati INT4 per 75 lingue, 29-38 MiB l'uno. Hermes non lo incorpora: costruisce nel nuovo repository NousResearch/hermes-asr, creato il 30 dicembre alle 15:32 UTC, un motore di circa 1 MB per sei piattaforme, fissato per hash come ripgrep. I pacchetti di lingua (circa 35 MB) si scaricano al primo uso, condivisi tra i profili; il motore gira in un processo a sé per clip, così un crash non porta giù il gateway. Limiti dichiarati: i clip sotto il secondo e mezzo (lingua indovinata nel 90% dei casi in inglese, 78% altrove); catalano e swahili restano su Whisper; lo streaming non c'è.

## Chi cambia, chi non se ne accorge

Chi ha scelto un altro provider o un'altra taglia di Whisper non cambia niente. Chi era sul default passa a TinyASR. Cambia invece una regola del 13 dicembre: senza provider esplicito si trascrive in locale anche per chi è dentro il piano Nous. La migrazione di configurazione (v67) cancella il `stt.local.model: base` che gli installer scrivevano a tutti; Whisper esce dall'extra `voice`, `stt-whisper` diventa `whisper` e si installa al primo uso.

## Dopo la 1.1.2

Nella stabile 1.1.2, del 28 dicembre alle 02:40, non c'è nulla di questo: la PR è del 30 pomeriggio, il merge di stanotte. C'è nella canary tagliata alle 06:47 di oggi, che nelle note di rilascio cita il commit 87713a6. Del browser desktop arriva invece solo la prima delle due PR di stamattina: #180038 (pagina a schermo intero), unita alle 06:43. La seconda, #180542 (scorciatoie, menu e stampa), è arrivata alle 06:52, dopo il tag: è su main, non nella canary.

Che il default cambi per tutti è il punto: Hermes sceglie di pesare meno e capire più lingue, accettando di perdere qualcosa su riunioni e clip brevissimi. Il banco di prova non è la tabella, ma la prima ventina di messaggi vocali veri.

---
*Fonti verificate: PR NousResearch/hermes-agent #180057 via API GitHub (merged_at 2026-12-31 00:52:14Z, merge commit 87713a6, 1512 aggiunte e 364 rimozioni su 124 file) con la tabella comparativa del PR; API GitHub repos/NousResearch/hermes-asr (creato 2026-12-30 15:32:27Z); API releases hermes-agent (v1.1.2 pubblicata 2026-12-28 02:40Z; canary.20261231T064742Z-v1.1.2 creata 06:47:44Z, pubblicata 07:29:54Z) e relativo corpo; API GitHub PR #180038 (merged 06:43:50Z) e #180542 (merged 06:52:36Z), compare canary.20261231T064742Z...main con ahead_by 18; scheda Hugging Face TelegramMessenger/TinyASR (data di pubblicazione 17 dic 2026) e copertura di settore (Voice AI Space). Discrepanze annotate: il report dà la PR come «in arrivo» come il post di @HermesWatcher, ma il merge era già avvenuto; non segnala la canary del 31/12; il titolo di The Defiant citato nel report non è stato verificato; i dati sui modelli concorrenti (Parakeet v3, Cohere Nano) sono presi dalla descrizione della PR e non erano nel report.*
