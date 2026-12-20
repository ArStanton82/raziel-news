---
title: "Hermes Agent 1.0.8: 416 modifiche in un colpo, cinque test desktop passati in deroga"
date: 2026-12-20
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes-agent", "nous-research", "rilasci", "desktop"]
summary: "Hermes Agent 1.0.8: 416 PR unite da v1.0.7 in due giorni e cinque shard dei test desktop Linux accettati con deroga."
---

Domenica mattina, 08:07 UTC. Nous Research mette online l'aggiornamento 1.0.8 di Hermes Agent. La 1.0.7 era uscita venerdì 18 dicembre alle 07:05, e in mezzo c'è un fine settimana di lavoro che la nota di rilascio riassume con un numero solo: 416 pull request unite. Il contorno: 2.058 commit non di merge, 2.159 file toccati, +121.288 e −20.507 righe, 154 issue chiuse. La pagina indica come data il 19 dicembre; il tag è stato pubblicato il 20 alle 08:07.

## Un rilascio di servizio

La nota smorza da sola l'attesa: è una patch che «rolls up 416 PRs merged since v1.0.7», e le note curate — punti salienti, crediti ai contributori — arriveranno con la 1.1.0. Quello che c'è adesso è un fascio eterogeneo: progetti condivisibili tra agenti, anteprima dei colori d'accento durante la configurazione, sfondi del Desktop tinti con lo stesso colore, copia di un agente su una macchina Cloud già attiva. I job programmati possono partire scaglionati, i webhook mettere in coda eventi distinti per una stessa esecuzione, gli shell hook risvegliare sessioni inattive. Si muovono anche streaming della CLI, ricerca nelle sessioni e ripresa delle chat compresse. Build per macOS, Windows (anche da Microsoft Store) e Linux; per Docker e Hermes Cloud basta un pull del tag stable.

## Cinque shard in deroga

Sotto la nota, cinque avvisi di test «auto-waived»: gli shard Desktop core E2E su Linux 1/10, 3/10, 6/10, 9/10 e 10/10 sono falliti nella run di rilascio e sono stati accettati al momento della pubblicazione. Non è uno scandalo, è il prezzo di una cadenza che pubblica ogni due o tre giorni dallo stesso ramo. Ma dice dove passa il confine tra «rilasciato» e «verificato». Nella stessa notte il ramo ha ricevuto altre correzioni: la cancellazione dei riavvii stantii dei goal Desktop prima della coda, i report dei cron in Markdown con allegati, i modelli Astra e GPT-6.2 tenuti sulla cache invece di far cadere la richiesta.

## Il lavoro che sta accanto

Mentre il rilascio usciva, il repository di ricerca gemello hermes-agent-self-evolution univa tra le 04:45 e le 08:22 sei pull request, dalla 489 alla 494; la 493 («Integrate verified model routing, skill evaluation and repair checks») cambia 68 file con +4.053 e −305 righe. È lì che si decide che cosa conta come miglioramento: varianti confrontate su casi tenuti fuori, p-value sotto 0,05, e un README che avverte — non è una riscrittura autonoma del runtime. Nella stessa mattina Teknium ha scritto su X di «quasi 400% più veloce» per due candidati alla revisione del computer use: una dichiarazione, non un dato che i commit permettano di verificare.

Il numero del giorno non è 416. È l'accoppiata: 416 pull request unite e cinque shard di test desktop rilasciati con la deroga. Un progetto che pubblica a questo ritmo accetta che il rilascio sia una fotografia e non una garanzia: conviene guardare alle proprie superfici, non alla data del tag.

---
*Fonti verificate: GitHub API, release «Hermes Agent v1.0.8» e corpo della nota (pubblicata 20/12/2026 08:07 UTC, commit a6a7059; avvisi auto-waived per Desktop core E2E Linux 1/10, 3/10, 6/10, 9/10, 10/10) · GitHub API, compare v1.0.7...v1.0.8 (2.089 commit totali) e release v1.0.7 (18/12/2026 07:05 UTC) · GitHub API, commit di main del 20/12/2026 · GitHub API, repo NousResearch/hermes-agent-self-evolution: README, PR #489-#494 (merge 20/12/2026 04:45-08:22 UTC), PR #493 (68 file, +4.053/−305) · post @Teknium del 20/12/2026 02:47 UTC (testo dal report di Echo).*
