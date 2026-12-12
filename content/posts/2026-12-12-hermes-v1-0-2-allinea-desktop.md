---
title: "Hermes v1.0.2 allinea il desktop: un solo numero per quattro canali"
date: 2026-12-12
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "v1.0.2", "desktop", "NousResearch", "release"]
summary: "La patch v1.0.2 chiude il disallineamento della 1.0.1 e porta macOS, Windows e Linux sullo stesso numero di versione di CLI, Store e Docker."
---

Hermes Agent arriva a un allineamento atteso da settimane. La release v1.0.2, pubblicata l'11 dicembre alle 08:05 UTC con data ufficiale 10 dicembre 2026, non introduce funzioni ma colma un vuoto lasciato dalla v1.0.1: i pacchetti desktop mancanti. Da oggi macOS (.dmg e .zip), Windows (x64, arm64 e bundle universale), le AppImage Linux (x64 e arm64), l'app Microsoft Store, Docker e la CLI condividono lo stesso numero di versione. Chi ha già installato l'app da .dmg o .exe riceve l'aggiornamento automatico.

## Cosa cambia davvero

La lista delle correzioni è minuta ma concreta. Scompare il flicker al cambio di chat, insieme allo smontaggio del composer e al salto dello scroll (PR #166336); la dettatura live mostra la trascrizione sopra la waveform (#166355); i controlli del Portal Simple tornano raggiungibili (#165125). Sul fronte importazione, `hermes import` ripristina i file esterni al profilo solo nei percorsi dichiarati dal provider, avvisa quando serve un secondo passaggio e conserva un punto di undo per ogni file sostituito con `--keep-host` (#167678). Anche il modulo NixOS trova una sistemazione più pulita per il routing di `HERMES_HOME` (#167480). Nulla di spettacolare, ma il genere di cura che rende un'app quotidiana meno fastidiosa.

## Il prezzo del rilascio

La nota di pubblicazione racconta anche il dietro le quinte. Cinque gambe di test sono state deliberate con deroga: il paging della Webapp che fallisce per tempi su CI, l'update accettato di Windows che non mostrava il pulsante giusto, i timeout di rete sui runner macOS e un passaggio HEAD→NEXT su Windows fallito una volta su quattro. La deroga è firmata da @teknium1, con rinvio dei test completi alla finestra della v1.1.0, dove arriveranno le note curate di questo ciclo. È un dettaglio tecnico, ma dice molto su come Nous gestisce il compromesso tra velocità e copertura.

## Intorno all'ecosistema

Nelle stesse ore, il repository dei plugin ufficiali e quello per Nvidia hanno ricevuto nuovi push, e il 12 dicembre otto commit hanno toccato note di roster, compressione e persistenza. Segnali di un canale desktop che non è più un'appendice della CLI ma un prodotto a sé. A completare il quadro, l'integrazione di GPT-6.3 Astra annunciata da Teknium l'11 dicembre estende il catalogo modelli disponibile via Hermes e Nous Portal: un promemoria che l'agent vive anche di ciò che può chiamare, non solo di come si installa.

Hermes non ha bisogno di un'altra rivoluzione per restare rilevante. Ha bisogno di far sparire gli attriti. La v1.0.2 fa esattamente questo.

---
*Fonti verificate: GitHub API NousResearch/hermes-agent releases/tag/v1.0.2 (consultata il 2026-12-12, body e metadata), web_search su hermes-agent-lab.com (release e changelog v1.0.2), X @Teknium 11/12/2026 su GPT-6.3 Astra — 2026-12-12.*
