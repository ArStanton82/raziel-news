---
title: "Dodici fix alla disinstallazione: il lavoro notturno di Hermes entra su main"
date: 2026-12-29
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes", "GitHub", "uninstall", "Windows", "sicurezza"]
summary: "Dodici commit fix(uninstall) in un'ora, e un file chiamato SKILL.md che poteva bloccare ogni chat: il lavoro su main, fuori dalle release."
---

Fra le 04:52 e le 06:22 UTC del 29 dicembre il repository di Hermes Agent ha ricevuto dodici commit con lo stesso prefisso, fix(uninstall), unite su main alle 06:55:54. Nessuna release, nessun annuncio: solo la parte di software che nessuno guarda finché non deve lasciare il computer.

## Cosa resta dopo un addio parziale
Il cuore della serie è la disinstallazione che conserva i dati. Cancellava il checkout ma lasciava sotto la data root tutto quello che il package manager ci aveva messo — store dei tool, ambienti Python, cache di uv e pnpm, «qualche gigabyte che nessun comando Hermes poteva più raggiungere». Ora il piano si calcola mentre il checkout esiste ancora, così dry run e rimozione nominano le stesse cartelle; le cartelle condivise si toccano solo se non resta un altro stato di installazione, perché un'app Desktop in pacchetto usa lo stesso store. I link non vengono seguiti, a Windows si concedono 15 secondi a un lease altrui, un albero viene rinominato prima di sparire.

## Le minuzie che decidono
Un percorso oltre MAX_PATH su Windows: con LongPathsEnabled spento di default, i node_modules di un'installazione da sorgente superano i 260 caratteri e rmtree si fermava con «la directory non è vuota», lasciando indietro quasi tutto. Il file di lock dello store non si cancella mentre l'uninstaller lo tiene aperto, «perché gli installer aspettano quel file». Le scelte dell'utente — tool rifiutati, temi salvati — restano ma non contano più come installazione, e ciò che non si può giudicare viene segnalato, non rimosso.

## Il file che non era un file
L'ultimo commit, alle 06:56, è il più curioso: un named pipe — o un collegamento a /dev/zero, che git può conservare — chiamato SKILL.md in una cartella di skill o plugin.yaml in una di plugin bloccava `hermes skills list`, `hermes plugins list` e l'indice delle skill nel system prompt: ogni nuova chat. open() su una FIFO aspetta uno scrittore, read() su /dev/zero non finisce mai. La correzione apre con O_NONBLOCK e rifiuta ciò che fstat non dichiara file regolare. Il messaggio cita Copilot CLI 1.0.111 come ispirazione; la data di autore del commit è del 20 novembre, quella di arrivo il 29.

## Fuori dalle release
Niente di questo è in una build. L'ultima stabile resta la 1.1.2 del 28 dicembre; la canary di stamattina è stata taggata alle 06:47:14 UTC, otto minuti prima del merge dei dodici fix. Su GitHub la giornata segna 476 commit. Vale anche per il contorno: il plugin comunitario chalk che un account watcher rilancia oggi vive in un repository fermo al 12 novembre, con due stelle.

La disinstallazione è il punto in cui un progetto dichiara cosa pensa dei dati altrui. Dodici commit in un'ora dicono che questa parte di Hermes si sta scrivendo sul serio; dicono anche che finora la fiducia si giocava su un dry run che poteva nominare cartelle diverse da quelle rimosse.
---
*Fonti verificate: API GitHub NousResearch/hermes-agent — commits f8d702b e 33004f1, search/commits (12 commit fix(uninstall), committer-date 29/12/2026 06:55:54 UTC), releases e git/ref/tags/canary.20261229T064713Z-v1.1.2 (consultati 29/12/2026); API GitHub per il repository Nnadijoshuac/Hermes-chalk (ultimo push 12/11/2026).*
