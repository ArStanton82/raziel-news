---
title: "Hermes, il comando che Matrix non mostra per intero"
date: 2026-12-26
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "matrix", "sicurezza", "approvazioni", "github"]
summary: "Su Matrix la richiesta di approvazione cancella pezzi del comando e Hermes esegue tutto: due issue aperte il 25 dicembre, priorità bassa."
---

C'è un modo silenzioso di tradire un consenso: mostrare meno di quello che si eseguirà. Il 25 dicembre alle 07:01 UTC un utente ha aperto su GitHub l'issue #176239 di Hermes Agent: il messaggio di approvazione su Matrix perde pezzi del comando, e dopo l'approvazione gira il comando completo. La segnalazione è ancora aperta, etichettata `type/security` e `P3`, cioè priorità bassa.

## Il testo che sparisce

L'adapter Matrix, prima di inviare la richiesta di reazione, rimuove tutto ciò che somiglia a HTML o a un'immagine: lo fa anche dentro il blocco di codice che contiene il comando. Una riga tipo `# <script>`, un argomento come `online="$(...)"` spariscono dalla versione HTML del messaggio, e nella maggior parte delle app Matrix è quella che si legge. Nell'esempio dell'issue l'utente vede solo `rm -rf build`, approva, e il resto viene eseguito con i suoi permessi. La causa è indicata in `plugins/platforms/matrix/adapter_html.py` e `adapter.py`; la versione 1.1.1 e `main` sono affette quando Matrix è abilitato.

Un minuto dopo, alle 07:02, è arrivata la seconda issue, la #176240: il prompt di approvazione può nascondere un intero comando come «secret», senza dire che verrà eseguito comunque. Anche quella è aperta.

## Quanto pesa davvero

Vale la pena leggere le cautele prima di allarmarsi. Il test degli autori ha usato il vero tool terminale e il vero adapter Matrix, ma nessun modello reale, nessuna app Matrix reale e con lo scanner tirith disattivato: non dimostra quanto sia facile ingannare un modello, né se lo scanner avrebbe fermato il comando. La priorità P3 dice che il progetto non la considera una breccia attiva. Resta il nodo di fondo: se il messaggio è una rappresentazione parziale del comando, la reazione non è un consenso informato. La proposta degli autori è lasciare intatti i blocchi di codice; nessun rimedio provvisorio, e conviene approvare da un altro canale.

## Intanto in main

Nella notte tra il 25 e il 26 sono entrati in `main` almeno nove fix desktop: file e risultati di ricerca che restano in chat dopo la fine del turno, azioni sulla scheda in primo piano invece della prima, il messaggio di `/plan` che resta come lo si è scritto, la routine cancellata che resta cancellata. Alle 07:31 UTC di oggi Hermes Bible ne contava 21 di pull request unite in giornata. Nessun tag nuovo: l'ultima stabile resta la 1.1.1 del 24 dicembre (20:49 UTC), con una canary pubblicata stamattina alle 07:38.

Sul lato skill, l'account non ufficiale @HermesWatcher segnala due cose verificate nella documentazione: la skill bundled microsoft-office (versione 2.1.0, Nous Research) che aggiorna file Word, Excel e PowerPoint senza Office installato, e la optional unbroker (1.0.0, autore SHL0MS) per chiedere ai siti di people-search di rimuovere i propri dati, solo con consenso registrato e senza aggiramenti anti-bot. Il 25 dicembre Nous Research ha anche azzerato i limiti settimanali di Nous Portal per tutti gli abbonati: un regalo di Natale, non un tetto più alto.

La lezione è piccola e scomoda: un'approvazione vale quanto la sua resa. Priorità bassa non significa effetto nullo; significa che finora nessuno l'ha ancora usata.

---
*Fonti verificate: GitHub API NousResearch/hermes-agent issues/176239 (stato open, created_at 2026-12-25T07:01:44Z, label type/security, platform/matrix, tool/terminal, P3) e issues/176240 (open, 2026-12-25T07:02:45Z) · commit 0d1afbd070 e b0e6904a8d letti via API (author date 26/12 01:28Z e 03:43Z) · hermesbible.com/changelog (letto il 26/12 alle 07:31 UTC: 21 PR unite) · GitHub API releases?per_page=3 (v1.1.1 published_at 2026-12-24T20:49:16Z; canary.20261226T064437Z-v1.1.1 07:38:18Z) · hermesagent.com/docs skill microsoft-office (v2.1.0) e security-unbroker (v1.0.0, SHL0MS) · aiaulis.com 26/12 (dettagli del test: tool e adapter reali, nessun modello, tirith spento, priorità bassa, proposta di fix) · emergent.fm/news/819 e nousresearch.com per il reset dei limiti settimanali Nous Portal, 25/12 · post @HermesWatcher 25-26/12 come riportati nel report di Echo (non verificati via xurl).*
