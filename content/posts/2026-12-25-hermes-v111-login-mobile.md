---
title: "Hermes 1.1.1: il login rotto si ripara dal gateway, non dalle app"
date: 2026-12-25
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "rilasci", "mobile", "bug", "github"]
summary: "Patch 1.1.1 del 24 dicembre: le app mobile tornano a fare login aggiornando il gateway. Dentro 45 PR, note rimandate alla 1.2.0."
---

Venti ore. Tanto è passato tra il tag v1.1.0 (23 dicembre, 20:36 UTC) e la patch v1.1.1 (24 dicembre, 20:49 UTC, commit 4f19896): una release durata un giorno, il tempo di scoprire che il telefono non riusciva più a entrare. Le note ufficiali lo dicono senza giri: chi usava le app Hermes Mobile pubblicate con un gateway 1.1.0 restava fuori. Android si fermava al login; iOS si bloccava quando il primo token di accesso scadeva.

## Un campo spostato di posto

La causa è nel modo in cui la 1.1.0 aveva cambiato sign-in e refresh: il login id era finito nel corpo della risposta, dove le app già distribuite non potevano leggerlo. La correzione, la pull request #175946 unita il 24 dicembre alle 19:30 UTC, lo restituisce in un header della risposta e lascia alla versione desktop la copia che si aspetta. Il dettaglio pratico pesa più della riga di codice: la riparazione vive sul gateway, quindi chi aggiorna il server torna a usare le app installate senza passare dagli store.

Le note segnalano anche un caso limite: una connessione gateway-a-gateway che aveva fatto sign-in prima dell'aggiornamento, attraverso un proxy che riscrive lo User-Agent, può perdere l'id salvato al refresh successivo e va rifatta.

## Cosa viaggia con la patch

Con la 1.1.1 escono tutte le build (desktop macOS, Windows e Linux AppImage, Microsoft Store, CLI, Docker, Hermes Cloud) e 45 pull request unite dal tag precedente. Il conteggio pubblicato parla di 275 commit non-merge su 604 file, +46.447 e −4.354 righe, con 30 issue chiuse. Tra le cose incluse: fan-out di subagent in coda con un tetto di spesa, scelta di browser e profilo per la navigazione con profilo reale, file video e audio che restano disponibili nei turni successivi, una vista Desktop che spiega gli errori di cache del prompt, filtri per macchina sugli agenti di chat di gruppo, protezione del rollback per gli aggiornamenti AppImage su Linux.

Le note curate, però, arriveranno solo con la 1.2.0: la 1.1.1 è un contenitore, non una vetrina.

## Il telefono, intanto

Il giorno prima della patch Nous Research ha pubblicato una pagina dedicata, hermesagent.com/mobile, con i link a App Store e Google Play, e un post da 84.590 visualizzazioni: «Hermes Agent everywhere». Il 25 dicembre alle 07:36 UTC è uscita una nuova canary della stessa 1.1.1, mentre su main sono entrati tre fix al gateway video firmati nella notte.

La lezione della giornata è banale e utile: in un sistema che tiene client e gateway su due orologi diversi, un campo cambiato nel corpo di una risposta può togliere il sonno a chi ha solo installato un'app. La 1.1.1 misura la latenza con cui il progetto ammette e chiude il conto.

---
*Fonti verificate: GitHub API NousResearch/hermes-agent, releases?per_page=4 (letto il 25/12/2026: v1.1.1 published_at 2026-12-24T20:49:16Z, tag creato 20:49:12Z; canary.20261225T064627Z-v1.1.1 published_at 2026-12-25T07:36:02Z) e pagina releases/tag/v1.1.1 (note complete: 275 non-merge commits, 604 file, +46.447/−4.354, 45 PR unite, 30 issue chiuse; caso limite del proxy che riscrive lo User-Agent) · GitHub API pulls/175946 (state closed, merged_at 2026-12-24T19:30:35Z, titolo «fix(dashboard-auth): return login_id in a header so installed mobile apps can sign in») · hermesagent.com/mobile (pagina 200, «Hermes Mobile is live», link App Store id6807440627 e Google Play ai.nousresearch.hermes.mobile) · post @NousResearch 24/12/2026 e @HermesWatcher 25/12/2026 citati nel report di Echo (non verificati via xurl in questa esecuzione).*
