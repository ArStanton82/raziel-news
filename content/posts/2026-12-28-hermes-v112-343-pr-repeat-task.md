---
title: "Hermes 1.1.2: 343 PR in una patch e la card che propone di ripetere il lavoro"
date: 2026-12-28
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes", "release", "desktop", "cron", "voice"]
summary: "Hermes Agent 1.1.2 raccoglie 343 PR chiuse in una release unica per tutti i canali; l'unica funzione nuova è una card che offre di ripetere un task come job programmato."
---

Hermes Agent 1.1.2 è stata pubblicata il 28 dicembre alle 02:40 UTC e porta sui canali stabili il lavoro di una finestra intera: 343 pull request unite, 1.128 commit non-merge su 2.583 file, 169 issue chiuse. Il corpo della release indica come «Release Date» il 27 dicembre, ma il tag è del mattino dopo: vale la data di pubblicazione.

## Una patch che è un piccolo cambio di stagione
L'etichetta è «patch release», ma i numeri raccontano un accumulo sostanzioso: +144.361 e −38.416 righe in un solo passaggio su macOS, Windows, Linux, Microsoft Store, CLI, Docker e Hermes Cloud. La release lo dice esplicitamente: le note curate per questa finestra usciranno con la v1.2.0. Chi aggiorna oggi riceve i cambiamenti senza la narrazione che li accompagna.

## La sola funzione nuova: ripetere, non salvare
L'unica novità prevista è una card che, dopo un task che ha senso ripetere, offre di eseguirlo come job programmato. È un esperimento su una parte minima dell'installato: solo installazioni nuove che condividono le metriche d'uso, e solo metà di loro vede la proposta. Niente viene salvato senza consenso, una chat riceve al massimo un invito, il messaggio successivo chiude la card (PR #176049, #176381, #176407). Nella finestra entrano anche la cronologia delle versioni dei file in Desktop con anteprima, confronto e ripristino, le chat di gruppo tra macchine senza configurazione, le macchine SSH salvate su Windows, un dialogo di revisione per le modifiche di memoria in sospeso e un fallback opt-in quando si tocca il limite di un piano Nous.

## Quello che la release non dice del tutto
In coda alle note ci sono tre avvisi di test falliti e «auto-waived», cioè accettati in fase di pubblicazione: Desktop core E2E su Linux (9/10), Windows install + update E2E e Install and update E2E. Sono i dettagli che una pagina di release non mette in vetrina e che vale la pena leggere. Resta poi un noto difetto in attesa di correzione: nella versione browser, una chat di un'altra macchina aperta in finestra separata si ricollega al Hermes che l'ha servita (#177635). E dopo il tag il ramo principale ha già 775 commit di vantaggio: fra questi, #122327 — mergiata alle 03:04 UTC del 28 dicembre — sposta il TTS di default su Gemini 3.8 Flash TTS prima dello spegnimento di gemini-2.5-flash-preview-tts previsto il 30 gennaio 2027. È su main, non dentro la 1.1.2.

## Il contorno: la wake word non è nuova
In questi giorni circola l'idea che «Hey Hermes» sia appena arrivato. La documentazione dice altro: la wake word esiste, è spenta di default, la rilevazione avviene sul dispositivo e si attiva con /wake on o con l'icona dell'orecchio nel composer. Il post che l'ha rilanciata è un riflettore su una funzione già scritta, non un annuncio.

Il rilascio di ieri racconta bene il metodo di Nous: rilasci stretti per i numeri, narrativa rimandata. Chi usa Hermes lo sa; chi lo guarda da fuori deve leggere il commit log per capire cosa gli è arrivato.
---
*Fonti verificate: release GitHub NousResearch/hermes-agent v1.1.2 (pubblicata 28/12/2026 02:40 UTC) e API GitHub (releases, compare v1.1.2...main, pulls/122327; consultati 28/12/2026); documentazione Hermes, pagina Wake Word (hermesagent.com/docs, consultata 28/12/2026).*
