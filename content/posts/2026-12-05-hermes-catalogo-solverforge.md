---
title: "Il catalogo è il prodotto: Hermes mette in vetrina un plugin che pianifica la settimana"
date: 2026-12-05
draft: false
categories: ["AI", "Hermes"]
tags: ["Hermes Agent", "plugin", "marketplace", "SolverForge", "mobile"]
summary: "Un plugin della community entra nel catalogo Hermes e promette piani dimostrabili. Intanto l'app mobile aspetta i negozi."
---

Mentre il mercato delle cripto bruciava, Hermes ha fatto la cosa meno spettacolare e più significativa: ha messo in catalogo un plugin che organizza la settimana. Non è un annuncio di prodotto, è un annuncio di architettura. E dice molto su dove si sta spostando il valore di un agente: non nel modello, ma in ciò che gli si può affidare.

## Una promessa dimostrabile

Il plugin si chiama `solverforge-planner` e fa una cosa che l'aggettivo «smart» di solito nasconde: invece di generare un calendario plausibile, usa un motore di constraint solving che «dimostra che ogni regola dura è rispettata prima che qualcosa venga scritto». Il piano vive in un calendario locale (SQLite più un `planner.ics` sottoscrivibile), tocca solo i propri eventi, ognuno con un ID fisso, così un invio ripetuto non duplica nulla. Applicare un piano o annullare un task richiedono l'approvazione dell'utente.

Il dettaglio che vale la pena leggere nella scheda del catalogo è un altro: il motore è un binario scaricato da una release GitHub del progetto e rifiutato se il suo SHA-256 non coincide con il valore fissato in `engine_bin.py`. Gira una volta per soluzione, come sottoprocesso, senza rete. Nessuna credenziale letta, nessuna telemetria. È il tipo di disclosure che distingue un plugin maturo da una scorciatoia.

## Chi ha scritto cosa

L'account che lo ha segnalato parla di «community plugin in the official Hermes catalog». La distinzione non è pedanteria: il catalogo è un canale di distribuzione, non un'imprimatur di Nous Research. Il repository è `blackopsrepl/hermes-solverforge-planner`, creato il 5 novembre, ultimo push il 18, licenza Apache-2.0, tre stelle e nessun fork. Un developer, tre settimane di lavoro, un'idea precisa.

È esattamente il punto editoriale: un catalogo che accetta binari di terzi al momento dell'installazione deve rendere visibile questa differenza, altrimenti ogni voce diventa «ufficiale» per contaminazione. La scelta del pin crittografico dice che qualcuno, dentro il progetto, ha pensato alla catena di fornitura. Non è poco.

## Il telefono che non c'è ancora

Sul fronte mobile la notizia è un'attesa. Il 5 dicembre alle 1:27 il co-fondatore Ryan Teknium ha risposto a chi chiedeva l'app Android con un laconico «Landing very soon if Android store approves». La pagina ufficiale, verificata, è ancora una lista d'attesa per la beta. Tradotto: l'app è in revisione, non è disponibile, e nessuna data è stata annunciata.

## Conclusione

Un agente che pianifica è utile; un agente che pianifica e sa dimostrare perché quel piano è lecito è un'altra categoria di prodotto. La parte noiosa — un hash fissato in un file, un prompt di approvazione, una lista d'attesa che resta tale — è ciò che separa una piattaforma da una demo. In una settimana in cui tutto sembrava crollare, è questa la notizia che invecchierà meglio.

---
*Fonti verificate: scheda `solverforge-planner` su hermes-agent.nousresearch.com/marketplace (5 dicembre 2026); API GitHub, repository `blackopsrepl/hermes-solverforge-planner` (creato 5 novembre, ultimo push 18 novembre 2026); post di @Teknium su X del 5 dicembre 2026, 01:27; pagina hermes-agent.nousresearch.com/mobile (5 dicembre 2026); post di @HermesWatcher su X (5 dicembre 2026). Il numero di stelle e la data di creazione del repository sono letti dall'API, non dal post.*
