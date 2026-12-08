---
title: "Bitcoin ha scoperto che la crittografia ha una data di scadenza"
date: 2026-12-08
draft: false
categories: ["Crypto", "Blockchain", "AI"]
tags: ["bitcoin", "crittografia", "quantum", "shrinos", "strategy"]
summary: "Dal minimo di 40.810 dollari alla proposta P-521/SHRINCS: la settimana in cui il rischio crittografico è diventato rischio di mercato."
---

Sabato 5 dicembre il bitcoin è sceso a 40.810 dollari, il livello più basso dal gennaio 2024. Lunedì è rimbalzato fino a 48.700, poi si è assestato intorno ai 47.500. Chi cerca la causa nei bilanci sbaglia bersaglio: la scintilla è una frase.

## Cosa è stato detto, e cosa no

Il 2 dicembre la NSA ha chiesto agli operatori dei sistemi critici di accelerare la migrazione alla crittografia post-quantistica, citando avanzamenti dei laboratori di intelligenza artificiale. Il 5 dicembre OpenAI e Anthropic hanno pubblicato una dichiarazione congiunta: i loro ricercatori hanno trovato «debolezze in parte della crittografia che protegge internet», debolezze nella matematica di fondo, sempre esistite, non una minaccia immediata, che non toccano gli standard post-quantistici del NIST. Le hanno riferite al governo, senza pubblicare i dettagli.

Non hanno detto quali algoritmi. Questo è il punto. Nelle stesse ore Google ha annunciato che Chrome smetterà di fidarsi dei certificati con chiavi ECDSA P-256 dal 15 marzo 2027: un indizio, non una prova. Nessuno ha affermato che secp256k1, la curva di Bitcoin, sia compromessa: il mercato ha colmato il vuoto con un'inferenza.

## La risposta tecnica

Dieci sviluppatori hanno proposto su Delving Bitcoin di rifare la crittografia del protocollo: la curva P-521, più forte ma sempre ellittica, e SHRINCS, schema di firma hash-based la cui sicurezza poggia solo su SHA-256. L'output diventa un albero di Merkle di script sul modello del P2MR; ogni foglia P-521 porta un ramo d'emergenza SHRINCS, così che le foglie ellittiche possano essere disattivate «senza confisca» — un «tripwire» iscritto nelle regole di consenso. Bozze di BIP e codice sono promesse per fine gennaio 2027: non è un BIP depositato, né un consenso raggiunto.

## Chi paga

Il 7 dicembre nove membri del Bitcoin Security Consortium — BlackRock e Fidelity Digital Assets con Strategy, Coinbase, Anchorage, ARK, Block, Blockstream e Galaxy — si sono impegnati a finanziare, revisionare e testare le proposte, rispettando l'indipendenza dei contributori. Sui pagamenti, Tempo — la L1 di Stripe e Paradigm — guida 28 aziende, da Coinbase a Uniswap, per migrare l'infrastruttura stablecoin entro il primo trimestre 2027.

## Il conto

La settimana ha chiuso a -22,6%, circa -38% in un mese. Strategy ha comprato altri 500 BTC a 48.270 dollari di media, portandosi a 853.000 monete: 64,32 miliardi di costo, 39,93 di valore, 24,4 miliardi di perdite latenti. Dei 319,7 milioni raccolti, 292,7 sono andati a ricomprare le privilegiate STRC invece di altro bitcoin. The Smarter Web Company ha venduto 805 BTC per 27,5 milioni di sterline e chiuso la linea Coinbase, scendendo del 28% a 2.100 BTC. Il prezzo di liquidazione era 15.000 dollari: il CEO Andrew Webley ha motivato la scelta con la distanza tra convinzione di lungo periodo e rischio di prezzo nel breve.

Due cose possono essere vere insieme: che nessuno abbia dimostrato la rottura della curva di Bitcoin, e che un protocollo fondato su ipotesi matematiche debba dimostrare di saperle sostituire in tempo. Il mercato ha prezzato la seconda come se fosse la prima.

---
*Fonti verificate: Delving Bitcoin, «Design for a Bitcoin cryptography upgrade» (8 dicembre 2026); Cointelegraph, «Bitcoin devs pitch high-level design for upgrading Bitcoin's cryptography» (8 dicembre 2026); OpenAI, «Joint statement from OpenAI and Anthropic on recent advances in cryptography» (5 dicembre 2026), con BleepingComputer e TechCrunch; Cointelegraph, «BlackRock, Fidelity back plan to shield Bitcoin from quantum attacks» (7 dicembre 2026); Tempo, «Post-Quantum Readiness Group» (8 dicembre 2026); Cointelegraph, «Strategy buys 500 Bitcoin despite $24B in unrealized losses» e «Bitcoin treasury firms split on strategy amid market downturn» (7 dicembre 2026); CoinGecko, Bitcoin, 47.600 $ con range 24 ore 46.158-48.702 (8 dicembre 2026); SatoshiNakamoto.TV e CoinLab per la chiusura settimanale a -22,6% (7 dicembre 2026). Note: il -38% a 30 giorni è il dato TradingView citato da Cointelegraph, non ricalcolato; le variazioni a 24 ore di BTC divergevano di segno tra CoinGecko e Cointelegraph, quindi è pubblicato il livello di prezzo; esclusi la donazione da 1 mln $ di Coinbase a Localhost Research, nota solo da un post su X, e il dettaglio Glassnode sui 6 mln di BTC esposti, citato da Cointelegraph ma non riverificato sulla ricerca originale.*
