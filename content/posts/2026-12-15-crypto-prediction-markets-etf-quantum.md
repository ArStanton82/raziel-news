---
title: "Prediction market al muro, ETF in ripresa e privacy in locale"
date: 2026-12-15
draft: false
categories: ["Crypto", "Blockchain"]
tags: ["prediction markets", "CFTC", "Bitcoin ETF", "quantum", "MiCA", "Trezor", "lunarproxy"]
summary: "24 stati fanno causa alla CFTC per le scommesse sportive tokenizzate, gli ETF tornano a +571 milioni e Vitalik costruisce un proxy privato: la crypto torna a discutere di confini."
---

La giornata del 15 dicembre tiene insieme tre fili che di solito non si incontrano: chi regola il gioco, chi custodisce i bitcoin e chi nasconde la domanda. La connessione è meno forzata di quanto sembri: è tutta questione di dove passa il confine tra mercato finanziario e scommessa, tra indirizzo vulnerabile e indirizzo fresco, tra richiesta e mittente.

## Gli stati contro la CFTC sui prediction market

Il fatto più pesante è istituzionale. Una coalizione bipartisan di 24 procuratori generali — guidata da Ohio, New York e Tennessee — ha citato in giudizio la CFTC davanti alla corte federale di Columbus per bloccare la nuova regola sui prediction market finalizzata il 4 dicembre ed efficace dall'8 febbraio 2027. L'accusa è doppia: violazione dell'Administrative Procedure Act e preemption illegittima delle leggi statali sul gioco d'azzardo.

La regola, voluta dalla presidenza Selig, qualifica gli event contract di Kalshi e simili come swap sotto il Dodd-Frank del 2010, rivendicando competenza esclusiva federale e un framework di public interest per valutare scommesse su sport — e, secondo i ricorrenti, anche su terrorismo, assassinii e guerre. Gli stati rispondono che scommettere sullo sport resta gambling, che il Congresso non ha mai inteso permettere scommesse su exchange regolati dalla CFTC e che la Commissione non ha valutato dipendenza, mercati truccati, vulnerabilità dei minori e impatto sui sistemi di licenze statali per scommesse sportive. La spaccatura è già nelle corti d'appello: la corte suprema del Massachusetts ha appena confermato il divieto per Kalshi nello stato, mentre un circuito federale aveva dato ragione a Ohio e Tennessee nel poter regolare quei contratti come gambling.

## ETF: +571 milioni dopo sei settimane di deflussi, on-chain: 824 mila BTC cambiano casa

Sul mercato, gli ETF spot bitcoin USA interrompono l'emorragia: 571 milioni di dollari di afflussi netti nella settimana al 11 dicembre, dopo sei settimane di deflussi per 7,8 miliardi (dati SoSoValue/Farside). Fidelity FBTC guida con 606 milioni, BlackRock IBIT aggiunge 42,2 milioni, ma dicembre resta negativo per 804 milioni: è rimbalzo, non inversione.

Contemporaneamente Glassnode misura la migrazione silenziosa legata al rischio quantistico: 824.000 BTC lasciati in 30 giorni da indirizzi con chiave esposta (riuso dell'indirizzo) verso indirizzi freschi, da 7,27 a 6,36 milioni di BTC esposti, 610.000 transazioni e oltre 30 miliardi di dollari mossi in una settimana secondo Chainalysis, con solo il 3% finito direttamente su exchange. Il dato, rilanciato da Bitcoin Magazine, non è vendita ma igiene delle chiavi: la minaccia non è imminente, la pulizia è già in corso.

## MiCA, stablecoin e un leak che brucia

In Europa le banche difendono il divieto MiCA sugli interessi per le stablecoin mentre l'industria — Aave in testa con Stani Kulechov — spinge per rimuoverlo. ECB ed EBA vorrebbero anzi estendere il divieto a lending, borrowing e staking che oggi aggirano la norma generando rendimento fuori perimetro. La Commissione, in review di MiCA fino a metà 2027, non ha ancora proposto modifiche: il fronte resta aperto.

Lo stesso giorno Trezor aggiorna il breach del partner logistico Skladon: alle ~27.000 spedizioni di agosto-novembre si aggiungono 114.133 clienti confermati il 9 e 13 dicembre — 10.169 ordini tra 8 novembre e 4 dicembre e 103.964 ordini vecchi del 2021 mai anonimizzati. Nomi, telefoni, indirizzi, email e dettagli ordine esposti; nessun seed coinvolto, ma rischio phishing fisico rilevante. Trezor ha tagliato la retention da 90 giorni a 24 ore post-consegna.

## Un proxy locale per non farsi schedare

Chiude il cerchio Vitalik Buterin: lunarproxy, daemon Go a libreria standard, espone un'API OpenAI-compatibile davanti a tre backend — Tor o ShadeNet per l'anonimato di rete, zkAPI per pagare senza rivelare l'identità, riscrittura locale del prompt con modello come qwen4:35b per offuscare lo stile. È alpha, è personale, è senza token, ma l'idea è chiara: se i provider chiusi non offrono TEE affidabili, la privacy va costruita sul proprio lato del cavo.

Tre storie diverse, una stessa domanda: chi controlla l'infrastruttura su cui passa il valore — la regola, la chiave, la richiesta — quando la tecnologia permette di spostare tutto altrove in una notte?

---
*Fonti verificate: Reuters 14/12/2026 + comunicati AG New York e Ohio AG 14/12/2026 + CoinDesk 14/12/2026 (24 stati vs CFTC, rule 4/12/2026, causa Columbus Ohio, esclusiva swap Dodd-Frank); Cointelegraph 14/12/2026 + TradingView/RTRS (ETF spot +$571M week ended 11/12, fine 6-week $7,8B outflow, SoSoValue/Farside, Fidelity $606M); AlphAI/Glassnode 14/12/2026 + The Coin Republic/Chainalysis 13/12/2026 (824K BTC da 7,27M a 6,36M, 610K tx, $30B, 3% a exchange); Crypto Briefing 14/12/2026 + BlockBoard + Euronews 22/09/2026 (MiCA interest ban, ECB/EBA estensione a lending/staking, Kulechov); Trezor blog 15/11/2026 aggiornato 14/12/2026 + The Block 14/12/2026 (Skladon 114.133 clienti, 10.169 + 103.964); GitHub vbuterin/lunarproxy + Crypto Briefing lunarproxy 15/12/2026 (Tor/ShadeNet, zkAPI, prompt rewriting) — consultate il 15/12/2026.*
