---
title: "Hermes impara dalle chat brevi: la correzione di due righe non si perde più"
date: 2027-01-01
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes", "Nous Research", "agenti AI", "memoria", "skill"]
summary: "Tre PR unite il 31 dicembre insegnano a Hermes a salvare le lezioni delle chat brevi. I numeri del test e il costo che cresce."
---

C'è un paradosso nell'apprendimento degli agenti: imparano molto dalle conversazioni lunghe e quasi nulla da quelle corte, che pure sono la maggioranza. Una correzione data in due battute — «no, usa l'altro formato» — spesso finisce nel nulla, perché Hermes rilegge le chat a intervalli fissi e da quelle brevi non ricava abbastanza materiale. Il 31 dicembre Nous Research ha unito tre pull request che cambiano il criterio: non più «quanto lavoro è passato», ma «c'è qualcosa da imparare». Le PR #178402, #178969 e #179180 sono entrate in `main` tra le 05:11 e le 05:28 UTC, come conferma l'API di GitHub.

## Il meccanismo

Il nuovo innesco è un segnale, non un timer: un file riscritto dopo una risposta, un comando che funziona dopo tentativi falliti, una skill caricata seguita da errori. In quei casi la revisione parte; se la chat non ha insegnato nulla, non parte affatto, e un fatto semplice può essere salvato in memoria direttamente da uno scambio breve. Una correzione salvata decade quando il file che correggeva viene aggiornato. Nessuna nuova impostazione: `skills.creation_nudge_interval` conserva il suo significato.

## I numeri, e il loro rovescio

La PR firma un confronto con `main`: 70 utenti simulati per lato, tre modelli, 893 compiti giusti su 924 contro 723. Per modello, DeepSeek V4.1 Flash passa da 52/92 a 80/92, Claude Sonnet 5.6 da 34/46 a 45/46, GPT-6.3 Astra da 36/46 a 46/46. Sono dati di un banco di prova, non di produzione, e per gli ultimi due i lati sono di quattro utenti: la direzione del guadagno conta più della misura. Il costo si sposta: le revisioni di Sonnet passano da 0,07 a 0,19 dollari per utente e il totale cresce del 4%, mentre per DeepSeek il totale cala del 2%. Su dieci giorni di chat reali di una macchina il sistema esegue il 49% delle revisioni di `main` e rilegge il 37% dei messaggi. Il rischio noto è dichiarato: una revisione successiva può indebolire o cancellare una regola insegnata dall'utente.

## La canary di stamattina

Le tre modifiche non sono ancora nella stabile v1.1.2 (28 dicembre): sono nella canary del 31 dicembre, pubblicata alle 07:29 UTC. E la canary di oggi, 1° gennaio (pubblicata alle 07:21 UTC), è già avanti: aggiunge sul desktop una pagina nativa `/mail`, una finestra `/mail` per la TUI e un'interfaccia `hermes mail` a riga di comando per configurare una casella senza portale, con approvazioni, posta trattenuta e calendario. Più la possibilità di vedere e modificare i modelli di riserva nel dialogo delle rotte.

## Conclusione

La direzione è chiara: meno revisioni, scelte meglio. È la differenza tra un agente che rilegge tutto per abitudine e uno che guarda solo dove ha imparato qualcosa. Resta da vedere se il banco di prova regge la quotidianità, e se il costo in più per i modelli grandi sarà ripagato da quell'apprendimento.

---
*Fonti verificate: API GitHub, PR #178402 (merged_at 31/12/2026 05:11 UTC, corpo con il confronto del 30/12), #178969 (05:19), #179180 (05:28) · release Hermes Agent canary.20261231T064742Z-v1.1.2 (31/12/2026, 07:29 UTC) · release canary.20270101T064715Z-v1.1.2 (1/1/2027, 07:21 UTC) · release stabile v1.1.2 (28/12/2026) · nota: il post @HermesWatcher del 1/1 presenta le tre PR come «coming», ma risultano già mergiate.*
