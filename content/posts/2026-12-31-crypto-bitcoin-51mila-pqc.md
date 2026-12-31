---
title: "Bitcoin risale a 51mila dollari mentre cinque agenzie mettono le curve da 256 bit fuori norma"
date: 2026-12-31
draft: false
categories: ["Crypto", "Blockchain"]
tags: ["bitcoin", "post-quantum", "waystone", "secp256k1", "nist"]
summary: "Il 7% di giovedì con 350 milioni di short liquidati arriva lo stesso giorno in cui NSA, NIST e CISA danno una scadenza alle curve ellittiche."
---
Bitcoin ha fatto più del 7% giovedì, toccando 51.629 dollari prima di rientrare: a metà mattina quota 50.971 dollari su CoinGecko (+4,5% in 24 ore), 50.943 su DefiLlama. Nelle 24 ore sono stati liquidati 424,8 milioni di dollari di posizioni bitcoin, l'82,4% dei quali short (CoinGlass, via Cointelegraph). Il rialzo è arrivato con minute della Fed da falchi e due notizie tecniche uscite fra il 30 e il 31.

La prima è un documento di cinque agenzie. La seconda è un compromesso tra sviluppatori.

## Cosa dicono le cinque agenzie

Lo statement congiunto di ODNI, ONCD, NSA, CISA e NIST, datato 30 dicembre, è il seguito di quello del 2 dicembre: le scoperte matematiche dei laboratori americani di frontline AI porrebbero un rischio alla crittografia a chiave pubblica tradizionale. La lista da migrare «in tempi accelerati» comprende DSA, i gruppi Diffie-Hellman deprecati (IKE 22, 23, 24), la crittografia pairing-based e le curve ellittiche a campo primo diverse da P-384 e P-521, «per esempio P-256 ed Ed25519». La curva secp256k1 di Bitcoin non è nominata, ma ricade nella categoria (lo notano sia Cointelegraph sia CoinDesk). DSA, Diffie-Hellman e pairing sono giudicati i più esposti: mitigazione immediata. Nello stesso giorno NIST ha pubblicato il calendario rivisto: le curve sotto i 384 bit sono deprecate ora, non più ammesse dopo il 31 dicembre 2027 (salvo verifica di firme già esistenti), RSA e P-384 o più grandi deprecate dopo il 31 dicembre 2028, tutto generalmente dismesso dopo il 2032. Lo statement cita l'ordine esecutivo 14412 di giugno 2026.

## Il compromesso Waystone

Poche ore prima del documento, Antoine Poinsot ha annunciato su Delving Bitcoin la revisione della proposta Waystone: il nuovo formato di indirizzo P2MR può proteggere i fondi con la sola secp256k1, scelta che la versione precedente vietava e che il rivale Hashstone concedeva. «Un cambiamento di consenso richiede un accordo vasto, e un tipo di output che impone una crittografia più forte in ogni foglia non l'avrebbe», scrive Poinsot, aggiungendo che «gli algoritmi noti non superano il livello di sicurezza di 128 bit per secp256k1» e che «non c'è motivo di panico». Matt Corallo ha detto a Delving Bitcoin che nuovi wallet basati solo su curve da 256 bit resterebbero «un errore significativo», ma che è una domanda diversa dall'avere un'opzione 256k1-only in P2MR oggi. CoinDesk ricorda che Waystone non congela monete, non blocca transazioni e non ha una data di attivazione.

## Perché il prezzo sale su una notizia di questo tipo

Sono due letture dello stesso paragrafo: per un sistema nazionale è un'urgenza, per Bitcoin è un'opzione in più. Le agenzie non hanno scritto «secp256k1»; gli sviluppatori hanno risposto lasciando l'alternativa e «raccomandando fortemente» quella nuova. Nessun attacco noto supera i 128 bit. Ma il calendario, una volta scritto, data anche l'argomento: un wallet creato oggi con la sola secp256k1 è un wallet costruito per essere migrato. È la lettura scomoda del compromesso di Corallo, e vale più di un 7% di giornata.

---
*Fonti verificate: NIST, USG Follow-Up Joint Statement on Post Quantum Cryptography (30 dic 2026, testo integrale); NIST CSRC, «Accelerating Cryptographic Algorithm Transition Timelines» (30 dic 2026, con le soglie 31/12/2027, 31/12/2028, 2032); Cointelegraph 31 dic 2026 (rialzo, 51.629 $, 424,8 mln di liquidazioni con 82,4% short via CoinGlass, minute Fed); Cointelegraph 31 dic 2026 «Bitcoin dev stands by Waystone compromise despite NSA warning» (cita Corallo su Delving Bitcoin); CoinDesk 30 dic 2026 «'Rough consensus' in sight…» (Poinsot, citazioni dirette, nessuna data di attivazione, i BIP annunciati); CoinGecko simple price e DefiLlama coins API per il livello di prezzo al 31 dic (50.971 $ e 50.943 $). Discrepanze annotate: il report attribuisce a Poinsot la frase su «more conservative cryptography», che nelle fonti primarie consultate non compare (la cautela sui nuovi wallet 256-bit è di Corallo); il numero di tre BIP viene da @BitcoinMagazine, non dalla fonte primaria; il report dava 350 mln $ di short liquidati, confermati come 82,4% di 424,8 mln $; il massimo intraday di 51.629 $ non è stato ritrovato in una seconda fonte indipendente sul momento esatto, ma il livello di 51.244 $ compare nel ticker Cointelegraph.*
