---
title: "Coinbase ammette 87,5 milioni: l'errore era un cambio di proprietario"
date: 2026-12-30
draft: false
categories: ["Crypto", "Blockchain"]
tags: ["coinbase", "solana", "cftc", "kalshi", "stablecoin", "etf"]
summary: "Il post-mortem di Coinbase sul Natale: 298 depositi falsi, 87,5 milioni di fondi societari. Lo stesso giorno un giudice ferma i perp single-stock."
---
Il 25 dicembre, fra le 07:45 e le 08:19 UTC, un attaccante si è fatto accreditare da Coinbase depositi Solana che non esistevano. Il post-mortem pubblicato il 29 dicembre quantifica il danno in 87,5 milioni di dollari di fondi societari, circa l'1% degli 8,6 miliardi di liquidità dichiarati al 30 settembre; nessun fondo dei clienti è stato toccato. Il punto è la falla: un'invariante sbagliata.

## Cambiare padrone alla stessa casella

Su Solana i token stanno in account con un indirizzo e un proprietario. Il proprietario può autorizzare qualcun altro a chiudere un account e un account chiuso può essere riaperto allo stesso indirizzo con un padrone diverso. L'attaccante ha sfruttato esattamente questo: ha creato un account vuoto con l'indirizzo di deposito di Coinbase come proprietario, poi nella stessa transazione lo ha chiuso, riaperto con il proprio wallet e ci ha inviato i token. Coinbase confrontava i saldi per indirizzo, senza considerare che il proprietario potesse cambiare dentro la stessa transazione. In tutto 298 depositi falsi su 54 account: rilevati alle 07:53, otto minuti dopo il primo, congelati alle 08:16, corretti alle 09:09. Coinbase dice di aver bloccato 42 depositi per 16,2 milioni e recuperato circa 11 milioni prima che fossero prelevati. Secondo il blog i primi test risalgono al 28 maggio 2025, con indirizzi fittizi; quelli verso Coinbase a giugno 2026.

## Lo stesso giorno, la CFTC resta fermata

La decisione di un giudice federale di New York ha congelato le approvazioni del 3 novembre con cui la CFTC aveva ammesso Kalshi, Coinbase Derivatives e Bitnomial a listare perpetual su singole azioni. La giudice Lorna Schofield (S.D.N.Y., Capital Markets Alliance Association v. CFTC) ha concesso la preliminary injunction: i contratti somigliano più a swap di competenza SEC che a future, e la CFTC «ha agito irragionevolmente» approvandoli senza spiegazioni. Sette giorni per adeguarsi; Michael Selig annuncia ricorso al Second Circuit, che non sospende il termine. Kalshi aveva 103 prodotti al 1° dicembre, partendo da quattro il 3 novembre, con 10,75 miliardi di volume nel mese. L'ordine riguarda solo i contratti su singole azioni.

## In fila: licenze e chiusure

Intanto l'OCC ha sette domande di licenza stablecoin Pending e sette richieste di waiver, in gran parte dagli stessi nomi, con Fidelity Digital Assets ultima il 28 dicembre; il GENIUS Act entra in vigore il 18 gennaio 2027 e l'OCC decide entro 120 giorni, poi scatta il silenzio-assenso. 21Shares chiude altri tre ETF USA (TETH, TSOL, TDOG): ultimo giorno di scambi il 28 gennaio, liquidazione il 4 febbraio. Con i sei annunciati pochi giorni prima, a gennaio gli ETF chiusi dall'emittente diventano nove; il suo Ethereum staking aveva raccolto 30,6 milioni dal lancio, contro i 10,8 miliardi di BlackRock.

La settimana racconta due tendenze: la finanza crypto cresce in volume e sbatte contro i confini giurisdizionali, mentre i prodotti più piccoli si sfoltiscono. Un anno che si chiude con 87,5 milioni persi per un controllo mancante e un via libera regolatorio sospeso con sette giorni di tempo.

---
*Fonti verificate: blog Coinbase «Update on our December 25 2026 incident» (29 dic 2026); Cointelegraph (30 dic 2026, conferma 298/54, 16,2 mln, 11 mln, 8 minuti); CourtListener, Opinion & Order n. 110, Capital Markets Alliance Assoc. v. CFTC, 1:26-cv-09608, 29 dic 2026; CoinDesk (29 dic 2026, volume Kalshi 10,75 mld e 103 prodotti) e Bloomberg Law / Reuters / The Defiant per il termine e l'appello; pagina OCC GENIUS Act (tabelle al 30 dic 2026: 7 domande e 7 waiver, tutte Pending); comunicato 21Shares via GlobeNewswire (29 dic 2026) e Cointelegraph (9 ETF, flussi Farside). Discrepanze annotate: il blog Coinbase riporta il riavvio dei depositi Solana alle 10:24 UTC nel testo e alle 10:49 UTC nella cronologia; la cifra di 87,5 mln è del blog (BitOK stimava 87,6); il report descriveva i contratti come «più simili a swap di competenza SEC», la formulazione del giudice è «likely security-based swaps».*
