---
title: "Due furti, nessun bug: quando la chiave è la vulnerabilità"
date: 2026-11-30
draft: false
categories: ["Crypto", "Blockchain"]
tags: ["sicurezza", "BNB Chain", "exchange", "accessi", "phishing"]
summary: "Un account con diritto di conio e una password indovinata: due incidenti lontani con la stessa radice, il permesso."
---

Due furti, migliaia di chilometri di distanza, la stessa radice: nel 2026 il modo più economico di svuotare una cassa non è trovare una falla nel codice, ma ottenere un permesso che il codice considera legittimo. Una storia riguarda un protocollo DeFi su BNB Chain, l'altra un exchange cileno e i dati di 190 mila clienti. Nessuna delle due è crittografia rotta.

## Il conio come arma

Domenica 29 novembre un account con poteri di governance di Pots Money ha creato un miliardo di token IBS e li ha venduti contro il pool IBS/USDT su PancakeSwap. Cointelegraph e chainaiwire concordano sul meccanismo: circa 5,71 milioni di dollari in USDT usciti dal pool, 5.710.306 nella prima vendita e altri 14.213 un minuto dopo, con poche decine di dollari di liquidità rimaste. IBS, che il protocollo presentava con un pavimento a un dollaro, è passato da 4,40 dollari a quasi zero in un'ora. Blockaid ha segnalato l'attacco mentre era in corso; PeckShield ha tracciato i fondi su un wallet identificato, senza stabilire chi controllasse l'account. Pots Money non aveva indicato i liquidity provider colpiti né un piano di recupero. Nessuna sofisticazione: bastava poter firmare una transazione che il contratto prevedeva.

## Una password indovinata

Il 19 novembre Buda ha rilevato e bloccato un accesso non autorizzato al proprio sistema di contabilità, Odoo. L'attaccante è entrato dalla casella di un collaboratore esterno dopo aver indovinato la sua password. Nella nota del co-fondatore Juan Ignacio Donoso, pubblicata il 26 novembre, l'exchange parla di circa 190 mila persone coinvolte tra Cile, Colombia e Perù, su oltre 800 mila account dichiarati, e indica i dati copiati: nomi e numeri di documento, commissioni fatturate e, per alcuni clienti colombiani, email, telefono e spesso indirizzo. Non risultano accessi a piattaforma, wallet, fondi o password: il bersaglio era un sistema esterno, che non custodisce chiavi. È la differenza tra danno reputazionale e patrimoniale, ma è anche ciò che rende l'incidente facile da sottovalutare: nomi, documenti e indirizzi bastano a costruire un phishing credibile, o un attacco fisico. CertiK ne ha contati sette in Sud America nel primo semestre 2025.

## Il perimetro, non il lucchetto

Le due storie si somigliano anche nel modo in cui vengono raccontate: come incidenti, non come sintomi. Il rapporto Hacken sul terzo trimestre 2026 contava 1,18 miliardi di dollari persi in 107 episodi, il 77% dei quali per fornitori compromessi, correzioni annunciate ma non distribuite o componenti fuori dal perimetro di revisione. Il contratto di Pots Money funzionava come scritto, e la funzione che creava token esisteva per un motivo: il problema era chi poteva chiamarla, e con quale supervisione.

## Conclusione

La domanda utile non è se un protocollo sia «auditato», ma quante chiavi possono creare valore dal nulla e chi le impugna; non se un exchange cifri i wallet, ma quanto un fornitore esterno possa leggere la sua contabilità con una password sola. I permessi, a differenza del codice, non hanno bisogno di un exploit per essere sfruttati.

---
*Fonti verificate: Cointelegraph, «Pots Money IBS exploit drains $5.71M in USDT on BNB Chain» (29/11/2026), con alert PeckShield e ripresa TokenPost; chainaiwire, ricostruzione on-chain dell'exploit (29/11/2026); CryptoTimes e Matchsystems/Blockaid sullo stesso episodio (29/11/2026); blog Buda.com, «Incidente de seguridad en el sistema de contabilidad externo», Juan Ignacio Donoso (26/11/2026); Cointelegraph, «Buda says hacker accessed 190K customers' data by guessing a password» (30/11/2026); Hacken Q3 2026 report e CertiK, citati da Cointelegraph.*
