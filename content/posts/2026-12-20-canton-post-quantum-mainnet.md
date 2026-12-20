---
title: "Canton attiva le firme post-quantum: la rete può, i wallet devono ancora migrare"
date: 2026-12-20
draft: false
categories: ["Crypto", "Blockchain"]
tags: ["canton", "post-quantum", "ml-dsa", "crittografia", "istituzioni"]
summary: "Canton attiva ML-DSA-65 sul mainnet undici giorni dopo l'annuncio. La protezione è su richiesta: le chiavi esistenti si cambiano nel 2027."
---

Sabato 19 dicembre, 9:43 del mattino sulla costa est: Canton Network scrive su X che la firma post-quantum «è ora disponibile per l'uso in produzione sul MainNet». Sono passati undici giorni dall'annuncio della fondazione, arrivato l'8 dicembre, che accelerava un piano che il settore immaginava come un cantiere lungo. DevNet il 14, TestNet il 15, mainnet il 19, con un aggiornamento straordinario del sincronizzatore (Logical Synchronizer Upgrade) preceduto dal congelamento della topologia di 24 ore.

## Cosa è cambiato

Lo schema attivo è ML-DSA-65, standardizzato dal NIST (FIPS 204), quello che deve proteggere le firme dai computer quantistici che un giorno sapranno forgiarle. La rete lo supportava già in modalità sperimentale; da sabato è produzione. I super validator hanno votato 13 a 0, secondo il tracker di governance CCTools citato da The Block. Tutti i nodi dovevano installare la patch Splice 0.10.6 prima del passaggio: chi non l'avesse fatto si sarebbe fermato fino all'aggiornamento, avverte la fondazione.

## Su richiesta, non per tutti

Il dettaglio che la comunicazione tende a far scivolare via: è opt-in. Per usare le nuove firme un utente deve spostare gli asset su un wallet compatibile; abbinandolo a un validator configurato per ML-DSA-65 la protezione si estende anche alle firme del validator. Chi vuole cambiare le chiavi su wallet e validator esistenti dovrà aspettare il primo trimestre del 2027; ML-DSA-87, SLH-DSA e la crittografia post-quantum sono attesi nel primo semestre, con il set completo entro luglio. La fondazione ammette che il supporto dei wallet «varierà al lancio» e che gli istituti dovranno accordarsi con custodi, produttori di hardware e HSM, anche per testare transazioni più pesanti ai volumi di punta.

## Perché la fretta

Canton cita l'advisory della NSA del 2 dicembre, che chiede ai sistemi di sicurezza nazionale di accelerare la transizione alla crittografia post-quantum. La carta che gioca è l'agilità crittografica: un livello modulare che tiene stato e identità indipendenti dall'algoritmo, così si può cambiare metodo senza riscrivere il registro. Sul fronte della privacy, la rete condivide i dati solo con chi ne ha bisogno, il che limita l'esposizione agli attacchi «raccogli oggi, decifra domani». Nel 2027 il piano sale di livello: crittografia ibrida X-Wing e ML-KEM-1024, AES-256 al posto di AES-128, TLS 1.3 di default, SHA-384 più avanti.

## Il punto di misura

Pochi giorni prima, il 17-18 dicembre, anche Bittensor aveva ruotato i validator sul post-quantum lasciando volontaria la migrazione dei wallet individuali. Il settore si muove, ma attivare un algoritmo non è migrare un patrimonio di chiavi: tra il mainnet abilitato e i wallet degli istituti c'è di mezzo il primo trimestre del 2027. La domanda da fare a chi usa Canton non è se la rete sappia firmare post-quantum, ma quanti dei suoi saldi stiano già su un wallet che lo fa.

---
*Fonti verificate: Canton Foundation, «Accelerating Canton Network's Post-Quantum Roadmap: ML-DSA Activation in December 2026», 8/12/2026 (letta il 20/12: calendario DevNet 14/12, TestNet 15/12, mainnet 19/12, Splice 0.10.6, nodi non aggiornati fermi, roadmap Q1-Q2 2027 e luglio 2027) · Canton Network, press release «Canton Network Fast-Tracks Its First Post-Quantum Upgrade for Onchain Finance» (letto il 20/12: opt-in, wallet compatibile, chiavi esistenti Q1 2027, advisory NSA 2/12) · The Block, «Canton Network activates post-quantum signatures 11 days after fast-tracking rollout», 19/12/2026 (voto 13-0 dei super validator secondo CCTools, annuncio X alle 9:43 ET) · The Defiant, «Canton Network Activates Post-Quantum Signing on Mainnet», 19-20/12/2026 (passaggio facoltativo delle chiavi) · The Block, «Bittensor moves validators to post-quantum signatures», 18/12/2026, e Cointelegraph, 18/12/2026.*
