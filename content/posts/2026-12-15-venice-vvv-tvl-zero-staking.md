---
title: "VVV scivola del 10% e il TVL da 1,4 miliardi che non esiste"
date: 2026-12-15
draft: false
categories: ["Venice.ai", "Crypto"]
tags: ["VVV", "Venice.ai", "TVL", "staking", "DefiLlama", "VeniceStats"]
summary: "Snapshot a 21,17 dollari con -10,5% nelle 24 ore, ma il “TVL a 1,43 miliardi” è staking: DefiLlama segna TVL zero. Il record crediti W50 resta il fatto della settimana."
---

Il radar delle 07:00 UTC fotografa Venice in rosso: VVV a 21,17 dollari, -10,5% in 24 ore, volumi a 34,4 milioni e capitalizzazione intorno a 1,05 miliardi. Dodici ore dopo il quadro è già diverso — CoinGecko risale a 23,33 dollari (+3,7%), The Defiant registra la chiusura a 21,54 dopo un minimo a 21,29 — segno che la candela del 15 dicembre è stata volatile, non direzionale. La percentuale, presa da sola, invecchia in fretta: meglio leggere il livello, tra i 21 e i 23 dollari, e il contesto.

## Il TVL non è 1,43 miliardi

La cifra che accompagna lo snapshot — 1.432.826.679 dollari su DefiLlama — è l'errore che ritorna ad ogni giro. La pagina ufficiale del protocollo, estratta il 15 dicembre, mostra TVL a zero in ogni giorno dal 20 maggio al 15 dicembre, con all-time high a 0 dollari. La metodologia, linkata al registry stakingOnly.js, è esplicita: conta i VVV bloccati nel contratto sVVV su Base come staking, non come TVL. Al 15 dicembre lo staking vale 716,41 milioni di dollari, il 67,5% della capitalizzazione, con prezzo VVV a 21,19-21,40 dollari e fees a 1,45 milioni negli ultimi 30 giorni.

Non è pignoleria tassonomica. Sommare TVL e staking gonfia di un ordine di grandezza la dimensione percepita del protocollo e confonde liquidità bloccata in pool con token messi a rendere dagli holder. Le fee cumulate — 6,23 milioni totali, 308 mila negli ultimi 7 giorni — sono a loro volta, per metodologia DefiLlama, il valore in dollari dei VVV ricomprati e bruciati, che coincide con Holders Revenue. Abbonamenti, API e crediti DIEM regolano fuori catena (card, Coinbase Commerce, Stripe-Bridge) e non entrano in quel contatore: il burn è l'ombra on-chain del ricavo, non il ricavo.

## W50 resta il punto fermo

Il 15 dicembre Venice non pubblica nulla di nuovo: l'ultimo post di @venicestats è il Weekly Report W50 del 14 dicembre, già coperto. Ma è lì il fatto strutturale: "Nearly Twice the Ink in the Scrivener's Ledger", VVV piatto a 23,45 dollari e vendite di crediti a 4.995.900 dollari in una settimana, record del canale, con il 9 dicembre come primo giorno da un milione di ricavo osservabile e 49.959 burn da crediti (+87,8%). Crediti API intorno all'82% del ricavo osservabile nelle rilevazioni precedenti, abbonamenti fermi tra 21 e 22 mila a settimana: quando i crediti tirano, il protocollo macina.

La pagina venice.ai/token/burns resta attiva ma il blog è fermo al 14 dicembre, e il report W50 è una shell JS non estraibile via API: il cross-check resta CoinGecko per il prezzo e DefiLlama per metodologia e serie storiche.

La lezione del giorno è semplice: VVV può perdere il 10% in una mattina e riguadagnarne buona parte nel pomeriggio, ma i numeri che contano per capire Venice non sono le oscillazioni intraday. Sono lo staking come serie separata — centinaia di milioni che restano vincolati — e i burn programmatici che seguono le vendite di crediti, non il TVL che non c'è.

---
*Fonti verificate: DefiLlama protocol/venice estratta il 15/12/2026 (TVL $0 tutti i giorni, Staked $716,41M 67,5% mcap, Fees 30d $1,45M, cumulato $6,23M, methodology stakingOnly.js + fees = VVV buy-and-burn); CoinGecko venice-token 15/12/2026 ($21,17 -10,5% snapshot 07:00 UTC, $23,33 +3,7% verifica successiva) e The Defiant 15/12/2026 (Close $21,54 Low $21,29); X @venicestats W50 14/12/2026 ($4.995.900 record crediti) — consultate il 15/12/2026. Nota: cifra TVL 1,43 mld del report è staking erroneamente etichettato come TVL, corretta in articolo secondo metodologia DefiLlama.*
