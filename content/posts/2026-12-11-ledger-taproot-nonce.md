---
title: "Ledger, la correzione esisteva da un mese: nessuno l'aveva scritta nel changelog"
date: 2026-12-11
draft: false
categories: ["Crypto", "Blockchain"]
tags: ["ledger", "bitcoin", "taproot", "sicurezza", "galaxy-research"]
summary: "Nonce deboli nelle firme Taproot dell'app Bitcoin, corrette il 12 novembre senza una riga di changelog. Il conto lo fa Galaxy: 1.211 BTC come tetto."
---

Giovedì notte, alle 22:32 UTC, lo sviluppatore Robert Clarke ha pubblicato un avviso urgente per chi tiene bitcoin su indirizzi Taproot: i dispositivi con software precedente alla versione 2.6.0 possono esporre la chiave privata di quegli indirizzi. Nelle ore successive la segnalazione ha trovato conferme indipendenti e una quantificazione. La parte che merita attenzione non è l'allarme: è la cronologia della correzione.

## Il difetto

Taproot usa firme Schnorr, e ogni firma consuma un nonce, un numero segreto usato una volta sola. Se il nonce è prevedibile, chi osserva più firme dalla stessa chiave può ricavare la chiave privata. Clarke ha spiegato di aver assistito a svuotamenti in cui era colpito solo l'indirizzo `bc1p`, mentre gli altri della stessa frase di recupero restavano intatti. Lo sviluppatore Banteg ha indicato la causa nel modo in cui l'app Bitcoin costruiva le firme Taproot, con una soglia di una cinquantina di firme dallo stesso indirizzo; Alex Hanley ha detto di aver riprodotto il problema su un Nano S+ con la versione 2.4.6 dell'app. Oggi il fondatore di SlowMist, Cos, ha confermato la diagnosi: nonce deboli sotto la 2.6.0.

## La correzione, e il silenzio

La pull request che chiude il buco si chiama «Improve BIP-340 conformance», è stata aperta l'8 ottobre e mergiata il 19 ottobre da un contributore esterno, Salvatore Ingala. Il diff sostituisce il nonce generato dal chip con un nonce sintetico conforme a BIP-340 e aggiunge una verifica sul dispositivo prima della firma, al costo di circa 170 millisecondi su un Nano S+. La correzione è arrivata agli utenti con la versione 2.6.0 dell'app Bitcoin, il 12 novembre. Nel changelog pubblico di quella versione, secondo la ricostruzione di BlockTempo, non compare una riga sul cambio dei nonce.

## Quanto vale il rischio

Galaxy Research ha provato a misurarlo: gli indirizzi Taproot in circolazione valgono 185.111 BTC, lo 0,92% dell'offerta. Restringendo ai 51.855 indirizzi con almeno 0,001 BTC che hanno firmato 55 o più input, la cifra scende a 1.211 BTC, lo 0,006% della supply: un tetto, non un conto delle perdite. Fra il primo e il decimo dicembre Galaxy ha individuato 22 indirizzi svuotati in modo compatibile, tutti con 61 o più input, per 1,1 BTC mai più mossi. Con soglie diverse: 1.764 BTC a 30 input, 1.103 a 70.

## Cosa fare, e dove si confondono le versioni

Clarke parla di «Ledger OS 2.6.0», ma il 2.6.0 sul repository è la versione dell'app Bitcoin: chi controlla deve guardare l'app dentro Ledger Wallet, non solo il firmware. Aggiornare non cambia le chiavi già usate, quindi i fondi vanno spostati su un indirizzo nuovo, meglio se da una frase di recupero rigenerata. Le `bc1q` (firme ECDSA) e le frasi di recupero non risultano toccate.

Ledger non ha pubblicato alcun avviso, e non esiste un CVE. Una correzione silenziosa è meglio di nessuna correzione, ma per quattro settimane il rischio è rimasto addosso a chi riusa lo stesso indirizzo, senza che il changelog lo segnalasse. È lì, non nel bug, che si misura la trasparenza.

---
*Fonti verificate: avviso di Robert Clarke su X (10 dicembre 2026, 22:32 UTC); ForkLog (11 dicembre 2026); OnchainBeat (11 dicembre 2026); CryptoBriefing (10 dicembre 2026); Blockchain Posts (11 dicembre 2026); crypto.news, «Ledger Bitcoin wallet flaw could expose over 1,200 BTC, Galaxy warns» (11 dicembre 2026, 06:12 UTC), per i numeri Galaxy e la modifica ai nonce BIP-340; BlockTempo (11 dicembre 2026) per la ricostruzione della PR #574 e del changelog 2.6.0; API GitHub, `LedgerHQ/app-bitcoin` pull #574 «Improve BIP-340 conformance», aperta l'8 ottobre e mergiata il 19 ottobre 2026 alle 07:06 UTC; BSCN (11 dicembre 2026, 08:00 UTC) per l'assenza di dichiarazioni Ledger. Nota di verifica: il report dava la voce a un solo link, ma esistono almeno cinque testate indipendenti più la quantificazione Galaxy; resta un'ambiguità irrisolta fra firmware e app nella soglia «2.6.0», che l'articolo segnala invece di scegliere. Nessun CVE né PoC pubblico al momento della scrittura.*
