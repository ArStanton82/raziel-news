---
title: "Hermes 0.23.6: 586 PR in una patch e i canali di messaggistica escono dal core"
date: 2026-12-02
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "Nous Research", "plugin", "release"]
summary: "La patch 0.23.6 raccoglie 586 PR e sposta Feishu, QQ Bot, DingTalk e Weixin fuori dal core: la piattaforma si riorganizza attorno ai plugin."
---

Chiamarla «patch release» richiede una certa disinvoltura. Hermes Agent 0.23.6 è uscita questa mattina alle 05:35 UTC — la nota dichiara «Release Date: December 1», ma il timestamp dell'API è il 2 dicembre — e contiene un numero che sposta la prospettiva: 586 pull request unite dal rilascio precedente. Non è una correzione: è un ciclo di sviluppo intero compresso in un tag.

## Il patch come unità di misura

Le cifre della finestra, misurate al commit `a6d60eda2aa6`: 2.533 commit non-merge su 4.998 file, +165.466 e −103.936 righe, 586 PR unite e 974 issue chiuse. Il paradosso è che le note curate arriveranno solo con la 0.24.0, che documenterà tutto dal 0.23.0 in avanti. Fino ad allora il changelog resta, per ammissione degli stessi autori, incompleto «di proposito»: cita la cron Inbox su Desktop e Web, `/loop --forever`, `/mute` per chat, `/usage` con lo stato della cache dei prompt, l'avviso prima della scadenza di un accesso a Nous Portal.

## I canali escono dal core

La modifica sostanziale è architetturale e riguarda pochi setup: Feishu/Lark, QQ Bot, DingTalk e Weixin ora girano come plugin e non più dentro il core. Chi li usava se li ritrova installati automaticamente; Feishu arriva di default e resta inerte finché non viene configurato. Nella stessa finestra spariscono i provider di memoria ByteRover e RetainDB.

Letta come sequenza, l'operazione dice più di un riordino: la superficie di integrazione si sposta fuori dal repository principale e il core resta più piccolo. È la direzione del catalogo plugin, dove entrano voci nuove con continuità — compresa quella di Venice, unita il 24 novembre. La release lo scrive en passant tra le modifiche «non documentate qui»: «una grande infornata di nuove voci di catalogo».

## Il Desktop nuovo è già in main, non in questa release

Il secondo cambiamento del giorno non è nella 0.23.6. La PR #152168, che «introduce redesigned agent workspace with classic recovery», è stata unita alle 06:28 UTC, cinquantatré minuti dopo la release: 1.391 file, +144.844 righe, una nuova shell predefinita con barra globale e split di navigazione, più un interruttore per tornare a quella classica. Le note lo dicono esplicitamente: chi ha installato il Desktop dall'installer «non cambia in questa release; si aggiorna con il prossimo rilascio bundle».

Chi legge il changelog e chi guarda main, insomma, non vedono la stessa cosa. Non è un errore: è il modo in cui funziona un progetto che fonde più velocemente di quanto riesca a raccontarsi.

## Il ritmo è il prodotto

Seicento PR in una patch dicono che la cadenza di fusione è ormai la vera caratteristica del progetto: il rilascio è un'istantanea, non un traguardo. Per chi lo usa la conseguenza è concreta: aggiornare è a basso rischio, ma non a impatto nullo — cambiano canali di messaggistica, spariscono due provider di memoria, e l'interfaccia che vedrai dipende da quale pacchetto hai installato. Con questo volume, il titolo non basta più a dire cosa è cambiato: conviene leggere il diff.

---
*Fonti verificate: GitHub API, release `v0.23.6` di NousResearch/hermes-agent (pubblicata 2026-12-02 05:35:59 UTC, letta il 2 dicembre); GitHub API, pull request #152168 (unita 2026-12-02 06:28:39 UTC); confronto `v0.23.5...v0.23.6` via API GitHub (2 dicembre).*
