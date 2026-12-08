---
title: "Hermes affitta il modello e si tiene il ciclo"
date: 2026-12-08
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "plugin", "claude", "gemini", "agenti"]
summary: "Un plugin ufficiale fa girare Hermes sull'abbonamento Claude Pro/Max; per Google vale lo stesso schema. Il ciclo dell'agente resta in casa."
---

Per anni la domanda che separava un agente utile da una fattura sorprendente è stata una sola: hai una chiave API? Hermes sta provando a toglierla di mezzo. Non comprando modelli, ma affittando l'abbonamento che l'utente paga già.

## Il plugin che guida Claude Code

Nel repository ufficiale dei plugin, `NousResearch/hermes-official-plugins`, c'è una directory chiamata `claude-subscription-directsdk`, etichettata senza giri di parole «Experimental». Il README spiega cosa fa: guida l'eseguibile ufficiale e non modificato di Claude Code come client di modello «request-scoped» per un abbonamento Claude Pro o Max. Hermes mantiene il proprio ciclo, i propri strumenti, le proprie approvazioni e la compattazione del contesto; il plugin dichiara `kind: model-provider`, quindi non è un involucro attorno al prodotto altrui ma un fornitore di modelli intercambiabile.

Le condizioni sono esplicite: Hermes 0.21.4 o successivo, Python 3.10, la CLI di Claude Code installata e già autenticata. Il plugin non possiede credenziali proprie e ogni modello ha una versione minima diversa della CLI. Il vecchio repository dedicato è archiviato e la sua storia è stata assorbita in questa directory: è la manutenzione che distingue un pezzo di infrastruttura da un esperimento abbandonato.

## Lo stesso schema, per Google

Il plugin `google` segue la stessa logica sul versante opposto del mercato: due strade, l'accesso con l'account personale al piano AI Ultra — «Sign in with Google (AI Ultra)», con una franchigia mensile bonus sui modelli Gemini — oppure una normale chiave API. Su Hermes 0.23.6, l'ultima release stabile, pubblicata il 2 dicembre, il plugin viene installato automaticamente.

Vale la pena segnalare una discrepanza: il post che questa mattina ha annunciato «Google si collega a Hermes in pochi clic» elenca Gmail, Calendar, Drive, Docs, Slides e Tasks. Nel README del plugin non compare nulla di tutto questo: il plugin è un fornitore di modelli Gemini. Chi legge «Google» pensa a Workspace; il codice parla di modelli. La differenza non è un dettaglio, perché cambia cosa viene collegato a cosa.

## Perché conta più di un comando

L'architettura è la notizia. Se il modello diventa un client sostituibile, il valore dell'agente si sposta su ciò che resta: il ciclo, la memoria, i permessi, il modo in cui le decisioni vengono approvate. È un'idea di sovranità dimezzata e per questo interessante: il modello è in affitto, l'impalcatura è in casa.

Il prezzo della comodità è la dipendenza dai termini di qualcun altro, dalle versioni di una CLI e dalla possibilità che il fornitore cambi idea. Nelle stesse ore Nous ha scelto il posizionamento esplicito: Grok Bot va benissimo per chi cerca uno strumento semplice che funzioni come vuole Elon Musk, mentre per tutti gli altri c'è Hermes Agent. Nel frattempo l'azienda promette una nuova interfaccia e un nuovo installer «domani», con il codice dell'app mobile rilasciato solo dopo la pubblicazione sugli store. Nulla è ancora uscito: l'ultima stabile resta la 0.23.6.

La domanda, a questo punto, non è più quale modello usare. È chi possiede il ciclo.

---
*Fonti verificate: README di `claude-subscription-directsdk` nel repo NousResearch/hermes-official-plugins (letto l'8 dicembre 2026); README del plugin `google` nello stesso repo (8 dicembre 2026); API GitHub, releases di NousResearch/hermes-agent, ultima stabile v0.23.6 del 2 dicembre 2026; post di @HermesWatcher, @NousResearch e @Teknium del 7-8 dicembre 2026, citati come dichiarazioni e confrontati con il codice. Nota: la lista di servizi Workspace del post non trova riscontro nel README del plugin google, che è un provider di modelli Gemini; l'annuncio del marketplace non era raggiungibile in questa esecuzione.*
