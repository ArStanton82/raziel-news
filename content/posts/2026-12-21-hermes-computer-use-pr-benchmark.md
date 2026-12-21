---
title: "Computer use in Hermes: il «3x più veloce» è il disegno, non l'ufficio"
date: 2026-12-21
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes-agent", "computer-use", "benchmark", "nous-research"]
summary: "Il PR 173479 di Hermes Agent misura 2,55 volte sul disegno a mano libera e +17% sui task d'ufficio: il 3x del post è il caso migliore, non la media."
---

Domenica sera l'account di monitoraggio @HermesWatcher annuncia che il prossimo aggiornamento di Hermes Agent porterà un computer use «più veloce e più economico»: nei test del team, scrive, un compito di disegno ha girato «3 volte più veloce a metà del costo», la modifica «è già unita», e in arrivo ci sono anche «regole di approvazione per singolo strumento». Il post ha 222 like e 10.042 visualizzazioni. La domanda utile non è se sia vero, ma dove stia il numero: nel codice, la risposta è più stretta e più interessante.

## Cosa c'è nel repository

La modifica è la pull request 173479, «feat(computer-use): speed up desktop tasks and reduce model costs in ordinary chats», unita al ramo principale il 20 dicembre alle 18:49 UTC: 59 file toccati, 3.035 righe aggiunte, 729 rimosse. Il corpo del PR elenca i test: tre compiti d'ufficio scendono da 191,3 a 159,4 secondi, con un costo stimato di API da 1,218 a 0,989 dollari; il disegno a mano libera scende da 337,3 a 132,1 secondi, da 1,383 a 0,785 dollari. Poi una seconda prova, su dieci compiti e contro la build precedente della stessa pull request, non contro il ramo principale: da 503,4 a 453,3 secondi e da 2,930 a 2,578 dollari. L'autore avverte che i due esperimenti non si sommano.

Traduzione: il «3x» esiste, ma è il disegno — 2,55 volte, con il costo al 57% — mentre sui compiti d'ufficio il guadagno è del 17% in tempo e del 19% in spesa. Il «metà del costo» del post vale per il caso migliore. Sono misure su chat ordinaria con modello Astra Low, in ambienti scriptati: l'autore scrive che su macOS la prova dal vivo non è passata perché il driver firmato non aveva i permessi di accessibilità, e su Windows i controlli sono driver, non benchmark con modello. I test macOS e Windows non sono parità tra piattaforme, e il testo lo dice.

## Non è nella 1.0.8

Il rilascio 1.0.8 è uscito la mattina del 20 dicembre, alle 08:07 UTC; la pull request è stata unita dieci ore dopo. Tra il tag 1.0.8 e il ramo principale sono 295 commit di distanza: «già unito» significa su main, non nella versione che si scarica. Chi aggiorna oggi non ha il computer use più rapido; chi segue main sì.

## La notte dopo

Tra le 02:00 e le 04:47 UTC del 21 dicembre, con atterraggio su main in due blocchi, alle 06:23 e alle 06:31, arrivano altri tredici commit computer-use, in due pull request (173893 e 173937). Il tema non è la velocità ma la sicurezza dell'input: aspettare un controllo che tarda senza indovinare un'attesa fissa, rifiutare un clic su un elemento che si è spostato dopo la cattura, chiedere una nuova cattura invece di riprovare a coordinate. L'altra metà del post si regge: la 173731, «per-tool allow/ask/deny policy», è unita il 20 dicembre alle 18:48, e con lei due PR sulle regole per destinatario e sulle schede di approvazione scadute.

Resta un fatto editoriale: il numero che gira non è il numero medio. Il computer use di Hermes sta diventando più prudente e più preciso — tredici correzioni in una notte dicono soprattutto quello — e più veloce dove il compito permette di rileggere il desktop invece di ricatturarlo. Il «3x» è la vetrina; il 17% è il pavimento.

---
*Fonti verificate: GitHub API, PR #173479 (unita 20/12/2026 18:49:24 UTC, +3.035/−729 su 59 file; benchmark 191,3→159,4 s e 337,3→132,1 s; seconda prova 503,4→453,3 s; 45/45 stati finali verificati) · GitHub API, compare v1.0.8...main (ahead_by 295) e release v1.0.8 (20/12/2026 08:07 UTC) · GitHub API, commit di main del 21/12/2026 (13 commit computer-use, author date 02:00–04:47 UTC, committer 06:23:37 e 06:31:16 UTC) e PR #173893, #173937, #173731 (unita 20/12/2026 18:48 UTC), #173749, #173763 · post @HermesWatcher del 20/12/2026 23:00 UTC (testo dal report di Echo).*
