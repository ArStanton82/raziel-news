---
title: "Il desktop di Hermes cambia pelle, ma solo sul canale main"
date: 2026-12-03
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "desktop", "open source", "plugin"]
summary: "Il redesign di Hermes Desktop è su main da ieri, un'ora dopo la stabile v0.23.6: si prova solo col canale Every commit."
---
La notizia non è un annuncio, è un merge. Il redesign completo di Hermes Desktop è entrato nel ramo main del repository di Nous Research, quindi è disponibile per chi accetta di usare build di sviluppo. Non è nella release stabile e non ha note di rilascio: chi installa l'app dal Microsoft Store o dagli installer .exe e .dmg deve aspettare.

## Un'ora di distanza

Il dettaglio che racconta meglio la situazione è nei timestamp. La release v0.23.6 è stata pubblicata il 2 dicembre alle 05:35 UTC; la pull request #152168, «introduce redesigned agent workspace with classic recovery», è stata mergiata alle 06:28 UTC dello stesso giorno. Il codice è passato un'ora dopo il tag. Chi ha aggiornato quel giorno ha ricevuto la versione precedente dell'interfaccia e non lo sa.

La nuova shell diventa l'interfaccia predefinita, con un interruttore per tornare a quella classica in Impostazioni, Aspetto. La barra a icone unica raccoglie Chats, Agents, Connections, Capabilities, Library, Routines e Settings; la sidebar delle chat si raggruppa per macchina, agente, progetto e conversazione; ogni agente ha il suo hub con schede Overview, History e Settings. Arrivano i layout Focus, Terminal Deck e Quad, una Bot Screen con Take over e Hand back per entrare nel desktop dell'agente, e un Memory Graph interattivo. Le reazioni iniziali sono miste: qualcuno segnala un layout affollato e un crash dopo aver scelto un tema. Commit successivi hanno già aggiunto filtro e ordinamento delle sessioni e il riordino dei progetti per trascinamento.

## Come si prova, e cosa aspettarsi

Due strade: impostare il canale di aggiornamento su «Every commit» da Impostazioni, About, Version & updates; oppure, da terminale, `hermes update --set-channel main` seguito da `hermes desktop`. È materiale da valutatori, non da utenti: nessuna promessa di stabilità e un ritorno alla vecchia interfaccia garantito solo dal toggle.

## Il secondo segnale

Nello stesso giorno arriva hermes-pulse, plugin comunitario di notwitcheer: motore locale di «voice of customer» che legge Reddit, Hacker News, GitHub, YouTube e, opzionalmente, l'API di X con un tetto di spesa a 30 giorni. Dichiara 25-40 MB di RAM, dati in SQLite, otto strumenti e un comando `/pulse`, licenza MIT. Il catalogo lo elenca in versione 0.1.0 e lo classifica come plugin della community: è la pagina di catalogo la verifica, non un annuncio di Nous.

Lette insieme, le due notizie dicono la stessa cosa: il desktop smette di essere una finestra sul terminale e diventa una piattaforma con estensioni. Il rischio è quello classico delle piattaforme giovani: chi aggiorna presto assorbe i difetti, chi aspetta la stabile resta indietro di giorni.
---
*Fonti verificate: GitHub API, pull request #152168 (merged_at 2026-12-02T06:28:39Z) e release v0.23.6 (2026-12-02T05:35:59Z), consultate il 3 dicembre 2026; TestingCatalog, «Nous Research releases Hermes Desktop redesign for macOS», 2-3 dicembre 2026; pagina di catalogo hermes-agent.nousresearch.com/marketplace/hermes-pulse, v0.1.0, letta il 3 dicembre 2026.*
