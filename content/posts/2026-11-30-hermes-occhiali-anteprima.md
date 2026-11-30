---
title: "Hermes sugli occhiali: l'anteprima arriva prima delle lenti"
date: 2026-11-30
draft: false
categories: ["AI", "Hermes"]
tags: ["hermes agent", "plugin", "smart glasses", "privacy", "gateway"]
summary: "Un plugin comunitario porta l'agente sugli occhiali smart: anteprima onesta, ma i limiti sono già scritti."
---

Un paio di occhiali che chiedono al tuo agente cosa stai guardando e ti rispondono all'orecchio: è la promessa di Hermes Glasses, il plugin comunitario comparso nel catalogo di Hermes e rilanciato oggi dall'account watcher @HermesWatcher. La tentazione è raccontarla come l'arrivo dell'agente nel mondo fisico. La scheda del plugin, però, dice cose che i video demo tacciono.

## Che cosa è, davvero

Non è un dispositivo né un firmware: è un gateway platform plugin, cioè lo stesso tipo di innesto con cui Hermes parla già con Telegram o Slack. La versione è la 0.6.9, l'autore è 100yenadmin (dieci plugin in catalogo) e il collegamento passa da un'app compagna sul telefono e da un WebSocket. Oltre agli occhiali Even Realities G2, il progetto elenca cuffie ESP32 con firmware xiaozhi, il pendente Omi, i Pebble tramite l'app Bobby e un percorso HTTP per chi non tiene aperta una connessione, come l'Apple Watch via scorciatoia Siri. Il dialogo resta sul gateway: memoria, cron, approvazioni e strumenti non si spostano sul dispositivo.

## Il conto della privacy è già scritto

Il punto notevole è che la documentazione dichiara i rischi prima che qualcuno li scopra. Lo stato è «v0.6.9 preview, non ancora testata su occhiali reali»: il lato Hermes è provato su simulatori e su un gateway vero con modelli veri, in CI sulle versioni 0.22.2, 0.23.0 e main, ma nessun occhiale, orologio, scatola vocale o pendente è stato usato sul campo. Poi c'è la parte che conta: un token di dispositivo è accesso pieno all'agente, scavalca la allowlist del gateway, chatta come l'utente e può rispondere alle richieste di approvazione. L'ascolto è in chiaro su tutte le interfacce, porta 8765, e si può limitare a localhost con una variabile d'ambiente; le foto vengono catturate anche automaticamente su parole chiave visive; l'audio passa dai servizi di trascrizione e sintesi configurati, che possono essere cloud. Chi installa sa cosa cede, oppure non ha letto.

## Lo stesso giorno, il core chiude una porta

Mentre il plugin si affacciava sul catalogo, il repository principale ha mergiato due correzioni arrivate da commit con data d'autore 17 novembre ed entrate in main oggi alle 06:49 UTC. La prima è la più significativa: uno strumento di plugin registrato dentro un toolset dichiarato dal core non accende più l'intero toolset, e il messaggio di commit spiega perché ora importa — i tool Feishu e xAI stanno per farlo, e senza la guardia quei toolset sarebbero arrivati su ogni piattaforma. La seconda ripara un controllo Nix che falliva quando grep usciva presto. È manutenzione, non un annuncio, ma dice dove si sta spostando il lavoro: non più aggiungere superfici, ma contenerle.

## Conclusione

Un'agente che guarda ciò che guardi tu è una soglia, non una funzione. Che l'anteprima lo dica con una riga di stato e un elenco di disclosure è più rassicurante di qualunque demo: la differenza tra un progetto serio e un giocattolo non è la promessa, è l'elenco di ciò che non ha ancora provato.

---
*Fonti verificate: Hermes Marketplace, scheda glasses-platform v0.6.9 e README (aggiornata 15 giorni fa, consultata il 30/11/2026); post @HermesWatcher del 30/11/2026; GitHub API NousResearch/hermes-agent, commit 14c58b5 e cfeaacb, commit date 30/11/2026 06:49 UTC; GitHub API releases hermes-agent (canary 30/11/2026 08:27 UTC).*
