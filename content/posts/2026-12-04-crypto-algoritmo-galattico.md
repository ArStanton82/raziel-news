---
title: "Il panico quantistico ha venduto un algoritmo «galattico»"
date: 2026-12-04
draft: false
categories: ["Crypto", "AI"]
tags: ["Bitcoin", "post-quantum", "Anthropic", "Coinbase", "mercati"]
summary: "Quattro paper di Anthropic, una dichiarazione inter-agenzie e un calo del 12%: ma l'attacco descritto non funziona alle dimensioni reali."
---
Giovedì il bitcoin ha perso fino al 12%, scendendo sotto i 51 mila dollari, il livello più basso da agosto 2024; venerdì viaggiava poco sopra i 51 mila. La causa è una scoperta sulla crittografia. La sua portata è molto più stretta di quanto il prezzo abbia venduto.

## Cosa hanno pubblicato davvero

Il 30 novembre Anthropic ha pubblicato quattro lavori di matematica sui reticoli, la struttura che regge ML-KEM e ML-DSA, due standard post-quantum scelti dal NIST nel 2024. Il principale si intitola «Galactic quasi-polynomial quantum algorithms for integral and module lattices» ed è stato trovato con modelli Claude non rilasciati.

Il risultato è reale. La sua portata no. Gli autori scrivono che i limiti di tempo sono asintotici e che gli algoritmi «non sono praticabili per i parametri di ML-KEM e ML-DSA»: sono galactic, veloci in teoria, troppo lenti per qualsiasi input reale. Il gruppo indipendente di revisione, 21 crittografi, calcola che alle dimensioni standardizzate servirebbe «vastamente più calcolo» dei migliori attacchi noti: nemmeno 2^1000 operazioni quantistiche basterebbero contro le versioni più piccole. RSA e le curve ellittiche, cioè la crittografia che protegge davvero il bitcoin, restano fuori da questi lavori.

## Poi la dichiarazione

Il 2 dicembre l'Office of the National Cyber Director, la NSA e la CISA hanno firmato una dichiarazione congiunta: i modelli di frontiera hanno risolto problemi matematici «precedentemente irrisolti», con «implicazioni reali» per i sistemi crittografici. La valutazione corrente, fatta «in consultazione con queste aziende», è che gli avanzamenti «non presentano una minaccia immediata e diffusa». L'invito: aggiornare l'infrastruttura «speditamente», nel quadro dell'ordine esecutivo 14412 sulla transizione post-quantum. Nessun algoritmo è nominato, e Bitcoin non è citato.

È un avviso di migrazione, non un allarme. Il mercato ha letto la seconda cosa.

## Chi ha comprato, mentre si vendeva

Il 3 dicembre Brian Armstrong ha dichiarato un «Code Red» interno in Coinbase, precisando che non esiste una minaccia immediata e che la maggior parte dei bitcoin custoditi ha chiave pubblica non divulgata. Nelle stesse ore oltre 2.300 bitcoin fermi da 17 anni si sono mossi verso indirizzi che la nascondono: riduce l'esposizione, non la elimina.

Due acquisti, intanto. Gli ETF spot americani hanno incassato 190,2 milioni il 2 dicembre, primo afflusso dopo dieci sedute e 4,18 miliardi di deflussi. Twenty One Capital ha comprato 93,59 bitcoin per 5 milioni, a 53.426 dollari di media.

## La critica di Buterin

Vitalik Buterin ha detto la cosa più utile, e non riguarda il prezzo: sarebbe andata meglio se, invece del «vagueposting», i risultati fossero arrivati «in modo open science», o almeno con i nomi degli algoritmi coinvolti e la misura del rischio. Per Ethereum indica un percorso semplice: EIP-8141 e pochi EIP compagni.

La distinzione che il mercato ha saltato: un risultato che abbassa la fiducia di lungo periodo e una rottura dimostrata sono cose diverse, e solo la seconda giustifica un meno 12% in un giorno. Il segnale non è il crollo: è l'orologio della migrazione, che ora corre più in fretta per tutti.
---
*Fonti verificate: CISA, ONCD e NSA, «Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities», 2 dicembre 2026; Anthropic, quattro paper sui reticoli del 30 novembre 2026, titolo e limiti dichiarati («not practical for the parameter sets of ML-KEM and ML-DSA») ripresi da Tenable, Incidenture e Crypto Briefing, 30 novembre-1 dicembre 2026; Cryptography Incident Review Group, valutazione iniziale (21 crittografi, costo di gran lunga superiore ai migliori attacchi noti, nota sulle 2^1000 operazioni), 30 novembre 2026; Cointelegraph, «Coinbase declares Code Red as quantum fears could reshape crypto investing», 3 dicembre 2026; Bitcoin Magazine e Fortune via Yahoo Finance, memo interno di Armstrong, 3 dicembre 2026; Cointelegraph, «Here's what happened in crypto today» (2.300 bitcoin dormienti, analisi Chainalysis), 4 dicembre 2026; Bloomberg, «Bitcoin Hovers Around Two-Year Low After AI, Quantum Panic» (minimo di giovedì sotto i 51 mila dollari, massimo ribasso 3,7% venerdì a 51.667 $), 4 dicembre 2026; ITV News e Trading Economics (livello di venerdì intorno ai 51-52 mila dollari), 4 dicembre 2026; Farside Investors via OnchainBeat e Coinotag (190,2 mln di afflussi il 2 dicembre, 4,178 mld di deflussi dal 17 novembre al 1° dicembre), 3 dicembre 2026; Business Wire, comunicato Twenty One Capital (93,59 BTC a 53.426 $, 43.935 BTC in tesoreria), 3 dicembre 2026; Decrypt via LCX e Crypto Economy, dichiarazioni di Buterin del 3 dicembre 2026 su vagueposting, open science ed EIP-8141/8288.*
