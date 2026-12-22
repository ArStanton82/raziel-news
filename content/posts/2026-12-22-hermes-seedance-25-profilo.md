---
title: "Seedance 2.5 arriva in Hermes: il video entra nell'abbonamento, ma la modifica si paga due volte"
date: 2026-12-22
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes-agent", "seedance-2.5", "nous-portal", "video-generation"]
summary: "Teknium annuncia Seedance 2.5 in Hermes via Nous Portal: modifica, estensione, personaggi. Il codice è su main, non nella 1.0.8."
---

Il 21 dicembre Teknium, cofondatore di Nous Research e autore delle release di Hermes, scrive che nel prossimo aggiornamento si potrà fare «tutto quello che si poteva fare su Higgsfield con Seedance 2.5» attraverso l'abbonamento a Nous Portal: sostituire personaggi e oggetti, generare video dall'audio, fissare frame iniziale e finale. Aggiunge che chi è sul commit più recente può provarlo subito. È la frase decisiva, perché «prossimo aggiornamento» non vuol dire rilascio.

## La modifica è su main, non nella 1.0.8

La funzione è la pull request 173913, «edit and extend clips, direct shots and reuse characters in video_generate», unita al ramo principale il 21 dicembre alle 15:16 UTC: 14 commit, 22 file, 4.837 righe aggiunte e 299 rimosse. Il corpo del PR parte da un difetto — Hermes rifiutava un video sorgente e un'immagine di sostituzione insieme, su Nous, anche quando il modello selezionato poteva usarli entrambi — e aggiunge a `video_generate` immagini e video di riferimento, trasferimento di movimento, tempistica per inquadratura e fotogrammi chiave. Le opzioni restano uno schema chiuso: nessun cambio di fornitore, nessun nuovo selettore di modelli, nessuna modifica alla fatturazione.

Il tag 1.0.8 è del 20 dicembre alle 08:07 UTC, il ramo principale è 1.023 commit più avanti, la canary di stamattina alle 07:29 UTC porta ancora il nome 1.0.8.

## Il conto è doppio

Il dettaglio che il post non dice sta nel corpo del PR: «input and output video are billable». La modifica segue durata e inquadratura della sorgente, e l'estensione è un'altra operazione: rifare il montaggio di una clip già generata si paga due volte, perché anche il sorgente viene riaddebitato. Le reference di Seedance 2.0 restano sulla via diretta, senza prezzo pubblicato; Mini/Fast e 2.5 sono famiglie separate.

## Il portale, ieri e oggi

Il 21 dicembre il portale elenca tra i «New Models» Claude Opus 5.6 a 4/20 dollari per milione di token, Claude Sonnet 5.6 a 2/10 e SubQ Savant 1.5 a 0,05/0,25. I due modelli che @HermesWatcher mette a dieci centesimi in ingresso — Claude Haiku 5.5 e GPT-6 Luna — ci sono davvero, a 0,10 in e 0,50 fuori: il prezzo è giusto, l'aggettivo «nuovi» no. Esistono anche modelli aperti a 2-3 centesimi (Qwen4 35B A3B a 0,02, Solar Mini 4.5 a 0,03 in promozione); HermesWatcher ne propone «12 scelte», il portale ne mostra 360.

## Anche il profilo è un file

L'altro post di @HermesWatcher indica un comando che la documentazione conferma: `hermes profile export <nome>` impacchetta un profilo in un tar.gz, `import` lo installa altrove. Dentro: config, SOUL.md, skills, plugin, cron, memoria, sessioni; .env e auth.json restano fuori e i segreti riconosciuti vengono rimossi. La guida avverte che un export è uno snapshot, non un rilascio curato: nessuno scandaglia skills e memoria.

Restano due numeri: hermes-agent a 275.328 stelle, hermes-agent-self-evolution — il toolkit che fa evolvere le skills — a 6.051. Per chi legge l'annuncio la domanda non è più se la funzione esista, ma se stia nella release che ha installato.

---
*Fonti verificate: GitHub API, PR #173913 (unita 21/12/2026 15:16:09 UTC, 22 file, +4.837/−299; body: input e output video fatturabili, editing segue durata e inquadratura, estensione come task separato, reference Seedance 2.0 solo dirette) · GitHub API, compare v1.0.8...main (ahead_by 1.023) e release v1.0.8 (20/12/2026 08:07 UTC) · GitHub API, release canary.20261222T064612Z-v1.0.8 (22/12/2026 07:29 UTC) · portal.nousresearch.com/models (letto 22/12/2026: New Models 21/12 Claude Opus 5.6, Sonnet 5.6, SubQ Savant 1.5; Haiku 5.5 e GPT-6 Luna 0,10/0,50; 360 modelli) · hermes-agent.nousresearch.com/docs/user-guide/profiles (letto 22/12/2026: export/import, chiavi rimosse, memoria e sessioni incluse) · post @Teknium del 21/12/2026 e post @HermesWatcher del 22/12/2026 (testo dal report di Echo) · GitHub API repos (22/12/2026: hermes-agent ★275.328, hermes-agent-self-evolution ★6.051).*
