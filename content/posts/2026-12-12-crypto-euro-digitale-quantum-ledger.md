---
title: "Crypto tra euro digitale agile e Bitcoin sotto stress quantistico"
date: 2026-12-12
draft: false
categories: ["Crypto", "Blockchain"]
tags: ["BCE", "euro digitale", "cryptoagility", "Bitcoin", "TD Cowen", "Ledger", "quantum", "Goldman Sachs"]
summary: "La BCE vuole un euro digitale che cambi crittografia al volo, Wall Street taglia i target su Bitcoin e Ledger conferma il flaw Taproot: una settimana di difesa."
---

È una settimana in cui la parola più usata in crypto non è «rialzo» ma «difesa». Dalla BCE a Wall Street fino ai portafogli hardware, il filo è lo stesso: come proteggere sistemi nati per durare decenni da minacce che evolvono in mesi.

## L'euro digitale che si riscrive

La Banca Centrale Europea sta valutando la «cryptoagility» per il futuro euro digitale: un'architettura capace di sostituire rapidamente gli algoritmi crittografici quando serva. Lo ha detto a Milano, l'11 dicembre, il membro del comitato esecutivo Piero Cipollone, citato da Reuters e ripreso da Cointelegraph: «We need to have systems with the inbuilt ability to continually update, so we're thinking about building an architecture that allows us to change the cryptography algorithms frequently and easily». Il ragionamento parte da un dato: l'accelerazione dell'AI sta rendendo la rottura degli schemi crittografici un evento potenzialmente ricorrente. L'euro digitale, ha aggiunto Cipollone, nascerà già quantum-safe, ma la cryptoagility è lo strato che permette di non dover ricostruire tutto quando la minaccia cambia. Il contesto aiuta a capire il timing: Consiglio e Parlamento UE hanno appena raggiunto l'accordo provvisorio sul quadro legale, con un pilot di dodici mesi atteso nella seconda metà del 2027 e un possibile lancio nel 2029.

## Bitcoin: target tagliati, proposte sul tavolo

Sul fronte opposto, il mercato fa i conti con la paura quantistica. TD Cowen ha tagliato il target di fine 2027 per Bitcoin a circa 104.000 dollari dai precedenti 159.000, un ribasso del 34,6% (104.038 contro 159.159), citando esplicitamente il selloff innescato dall'avviso congiunto di Casa Bianca, NSA e CISA del 2 dicembre. Il bitcoin era sceso fino a circa 40.800 dollari il 5 dicembre — minimo da gennaio 2024 — prima di risalire intorno ai 46.000. L'analista Lance Vitanza ha ridotto anche i target sui cinque treasury stock coperti e avverte: la ripresa dipenderà dai progressi verso una sicurezza quantum-resistant, con consenso sui protocolli nel 2027 e implementazione nel 2028. È una revisione di punto di partenza, non una bocciatura del network — ma Wall Street non nasconde che la tempistica non è garantita.

La risposta degli sviluppatori non si è fatta attendere. L'11 dicembre James O'Beirne ha presentato Hashcover, proposta che aggiunge a Bitcoin due soli tasselli — Pay-to-Merkle-Root e verifica di firme SHRINCS resistenti al quantum — senza toccare la curva secp256k1 né introdurre meccanismi di disattivazione. Nelle stesse ore, un contributor di Bitcoin Core ha rivendicato la prima transazione multisig SHRINCS post-quantum. Sono proposte precoci, con BIP attesi entro gennaio 2027: non una soluzione pronta, ma il segnale che la comunità ha messo il tema in cima alla lista.

## Ledger chiude il cerchio, Goldman fa un passo indietro

A ricordare che le vulnerabilità non sono solo teoriche ci ha pensato Ledger. L'azienda ha confermato l'11 dicembre che versioni dell'app Bitcoin precedenti alla 2.6.0 potevano esporre la chiave privata di un indirizzo Taproot (bc1p) dopo invii ripetuti dallo stesso indirizzo — una cinquantina di firme potevano bastare, secondo test indipendenti. Il fix era già stato distribuito a novembre con la versione 2.6.0, che adotta il metodo di generazione dei nonce previsto dallo standard BIP-340 invece di affidarsi al solo generatore hardware. Ledger ha precisato che la seed phrase non è compromessa, che gli account legacy e SegWit nativo non sono a rischio e che i soli Taproot mai usati in uscita non sono esposti. Galaxy Research stima in circa 1.211 BTC il tetto teorico a rischio e in 22 gli indirizzi svuotati tra l'1 e il 10 dicembre per circa 1,1 BTC: un danno contenuto, ma la raccomandazione resta di aggiornare e spostare i fondi se si è inviato da Taproot con app datata.

Nello stesso giorno, Goldman Sachs ha archiviato il suo Bitcoin Premium Income ETF prima ancora del lancio, con un filing Form AW alla SEC datato 10 dicembre. Il fondo, registrato ad aprile e pensato per combinare ETP spot su bitcoin e strategie covered-call, non aveva mai raccolto un dollaro. La decisione arriva otto giorni dopo la chiusura dell'acquisizione di NEOS Investments per 2,25 miliardi, che ha già portato in dote a Goldman una gamma di fondi a opzioni su crypto: meno bisogno di lanciarne uno nuovo, più ragioni per non duplicare l'offerta.

Tre storie diverse, una stessa lezione: in crypto la sicurezza non è un capitolo finale, è manutenzione continua.

---
*Fonti verificate: Reuters 11/12/2026 e Cointelegraph 12/12/2026 su BCE/Cipollone cryptoagility; Bitcoin Magazine 11/12/2026 e The Block 11/12/2026 su TD Cowen target $104.038 (Lance Vitanza); Bitcoin Magazine 11/12/2026 e Cointelegraph 11/12/2026 su Ledger app 2.6.0 / Galaxy Research 1.211 BTC tetto / 22 indirizzi; CoinDesk 11/12/2026 e Bitcoin Magazine 11/12/2026 su Goldman Sachs Form AW / NEOS $2.25B; X/Delving Bitcoin 11/12/2026 e CoinSnif/The Defiant su Hashcover (James O'Beirne, P2MR+SHRINCS) — 2026-12-12.*
