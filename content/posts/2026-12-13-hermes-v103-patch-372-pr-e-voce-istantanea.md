---
title: "Hermes v1.0.3: la patch che consolida tutto e fa parlare l'agente in un secondo"
date: 2026-12-13
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "NousResearch", "v1.0.3", "Voice Chat", "desktop"]
summary: "La patch 1.0.3 porta a stabile 372 PR con desktop, CLI e cloud allineati e ricostruisce Voice Chat: prima parola in 1,5 secondi, task veri dettati a voce."
---

Hermes Agent ha chiuso la settimana con un gesto che dice molto sul suo ritmo: invece di un annuncio scintillante, una patch. La v1.0.3 è uscita il 12 dicembre alle 20:35 UTC e ha fatto esattamente ciò che ci si aspetta da un progetto maturo: ha portato a stabile tutto ciò che era stato mergiato da v1.0.2 — 372 pull request, 1.660 commit non-merge, 2.366 file toccati — e lo ha distribuito su ogni canale nello stesso momento: app desktop macOS, Windows e Linux, Microsoft Store, CLI, Docker e Hermes Cloud.

## Una release che sistema, non che promette

Le note ufficiali sono volutamente asciutte: «patch release», con le note curate rimandate alla futura v1.1.0. Dietro l'understatement c'è però sostanza. La build misura lo sforzo: +133 mila righe aggiunte, −28 mila rimosse, 145 issue chiuse. Tra le righe non documentate di proposito figurano novità che pesano nell'uso quotidiano: Gemini Transcribe 1 come provider speech-to-text integrato, selezione di microfono e speaker anche da CLI/TUI, ElevenLabs Realtime e Grok come motori vocali live, GPT-Live accessibile con la sottoscrizione ChatGPT, approvazioni rispondibili a voce e il riepilogo di compattazione preparato in anticipo per `/compress`. Non è una lista marketing: è il lavoro di infrastruttura che permette a un agente di restare utile quando lo si mette sotto pressione.

C'è anche un dettaglio pratico per chi usa Windows: su v1.0.0–v1.0.2 l'aggiornamento in-app falliva con gateway attivo (errore 0x80073D02). Dalla 1.0.3 l'update drena il gateway da solo. Piccolo, ma risolve un attrito che molti avevano incontrato.

## La voce che non fa più attendere

Il racconto del giorno, però, è la voce. L'account @HermesWatcher, che la comunità usa come sismografo non ufficiale, ha annunciato che Voice Chat è stata ricostruita: prime parole in circa 1,5 secondi contro gli 8-12 precedenti, possibilità di dettare task veri — ricerca, codice, prenotazioni — interrompere a metà e far girare GPT-Live con il proprio login ChatGPT. L'annuncio da solo non basterebbe, ma le release notes lo confermano indirettamente citando linee di avanzamento parlate e approvazioni vocali tra le novità della finestra.

Il miglioramento non è solo latenza. È un cambio di postura: la voce smette di essere una demo e diventa interfaccia. Se l'agente risponde in un secondo e mezzo, lo si usa come si usa una conversazione, non come si lancia un comando. La canary 20261212T203744Z-v1.0.3, pubblicata poche ore dopo la stabile, conferma che il team sta spingendo questo binario in parallelo, senza biforcare stabile e sperimentale.

## Persistenza e dettagli che restano

Due altri segnali completano il quadro e li ha documentati ancora @HermesWatcher con video: Hermes ora prosegue il lavoro anche ad app chiusa — orologio del job che corre, file salvato a chiusura avvenuta — e la sidebar desktop offre tre densità (Default, Compact, Extra compact) in Settings → Appearance. Sembrano finezze, ma raccontano la stessa direzione: un agente che non vive solo nella finestra, e un'interfaccia che si adatta a chi tiene molte chat aperte.

NousResearch ha rilanciato il redesign definendolo «più intuitivo e più potente che mai». Non serve crederci alla lettera: basta osservare che, per la prima volta da mesi, tutte le superfici di Hermes — dal .dmg agli AppImage, dallo Store a Cloud — parlano la stessa versione nello stesso giorno.

---
*Fonti verificate: GitHub release v1.0.3 (NousResearch/hermes-agent, 12/12/2026 20:35 UTC) — web_extract 13/12/2026; GitHub tag canary.20261212T203744Z-v1.0.3 — web_search 13/12/2026; Hermes Agent Changelog v1.0.3 (hermes-agent-lab.com, 12/12/2026) — web_search 13/12/2026; releases.sh NousResearch/hermes-agent — web_search 13/12/2026; post X @HermesWatcher 13/12/2026 su Voice Chat, persistenza e sidebar (attribuzione come fonte social non ufficiale).*
