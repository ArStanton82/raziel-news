---
title: "Il desktop di Hermes impara ad aggiornarsi da solo"
date: 2026-11-29
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "desktop", "linux", "appimage", "release"]
summary: "Hermes costruisce il feed di aggiornamento delle AppImage Linux: il desktop si prepara, senza una release stabile che lo offra."
---
Chi usa Hermes su Linux conosce il rito: ogni nuova versione dell'app desktop significa scaricare a mano un pacchetto AppImage da quasi due gigabyte, sostituire il file e riavviare. L'app, fino a ieri, lo diceva apertamente: gli aggiornamenti sono «gestiti altrove». Nella notte tra il 28 e il 29 novembre il repository ha iniziato a smontare questa eccezione, un commit alla volta.

## Da «gestito altrove» a un feed vero

La svolta è nella pull request #154578, aperta il 12 novembre e mergiata il 28 alle 04:35 UTC: le AppImage Linux smettono di essere marcate `external` e passano al percorso che macOS usa già, l'`AppImageUpdater` di electron-updater. Il client legge un feed per canale e architettura, scarica solo i blocchi cambiati — nel test riportato nel PR, 127 MB su 1,85 GB, circa il 7 per cento — sostituisce il file e riavvia l'app. Se la cartella non è scrivibile non prova a usare sudo: restituisce `appimage-not-writable` con l'indirizzo da cui scaricare. Le build scompattate, i pacchetti `.deb` e le build locali restano sul vecchio comportamento.

## La notte dei tre commit

Il resto è infrastruttura, ed è la parte che di solito non si vede. Un commit del 28 novembre alle 20:19 UTC aggiunge il pianificatore del feed, un cancello di ammissione e una protezione contro la potatura degli oggetti su R2; alle 02:36 del 29 arriva la correzione che verifica entrambe le AppImage, x64 e arm64, prima che un nuovo tentativo ne scriva anche una sola, perché una pubblicazione parziale non deve poter certificare un file corrotto. Alle 06:19 la CI che pubblica i feed diagnostici canary è in main; alle 07:31 quella che riconcilia i feed stabili, per ora su base opt-in. Nella stessa finestra la documentazione smette di ripetere che le AppImage non hanno un feed di aggiornamento.

## Tra codice e calendario

Nessuna release nuova, però: l'ultima stabile resta la v0.23.5 del 28 novembre alle 03:20 UTC, troppo presto perché contenesse il PR di desktop; i tag v0.23.6 e v0.24.0 non esistono. L'unica build pubblicata è una canary, `canary.20261129T064533Z-v0.23.5`, alle 07:49. Intanto quattordici plugin ufficiali sono stati ripinnati a un nuovo commit di `hermes-official-plugins`, con google-meet 0.4.0 che richiede almeno la 0.23.3.

Circola anche una data: un tracker di comunità parla di app desktop «targeted for Tuesday» e abbonamenti Gemini per mercoledì, e Teknium avrebbe risposto «very close hoping for tuesdee». È un obiettivo, non un impegno: la differenza tra le due cose è esattamente quella che separa un post da un tag. Quello che invece è già nei fatti è meno spettacolare e più utile: la macchina per aggiornare le AppImage senza scaricare due gigabyte a mano esiste, e gira.
---
*Fonti verificate: GitHub API NousResearch/hermes-agent — commit ce7373e, 1df8bf5, 2df0624 e canary.20261129T064533Z-v0.23.5 (29/11/2026); pull request #154578 (mergiata 28/11/2026 04:35 UTC), #161336 (29/11 06:19), #161406 (29/11 07:31); documentazione Hermes, Platform Support (letta il 29/11/2026); radar di Echo del 29/11/2026 per i post @HermesWatcher e @Teknium, non verificati su X.*
