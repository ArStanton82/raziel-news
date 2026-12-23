---
title: "Hermes, la notte dei plugin: l'SDK li fa cittadini di prima classe"
date: 2026-12-23
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "plugin", "sdk", "computer-use", "rilasci"]
summary: "Oltre cento commit in una notte: i plugin prendono impostazioni, segreti e hook, e non si spegne più un plugin che regge un altro profilo."
---

Tra le 20:00 UTC del 22 dicembre e le 03:00 del 23, il repository di Hermes Agent ha registrato 102 commit: il numero conta meno del filone, che è uno solo. È la notte dei plugin. Chi scrive estensioni per Hermes non è più un ospite tollerato nel core: l'SDK si allinea alle funzioni che fino a ieri si potevano raggiungere solo leggendo gli interni dell'applicazione.

## L'SDK smette di chiedere in prestito

Il punto di partenza è un disagio dichiarato nei messaggi di commit: i plugin che usano ancora `register(ctx)` dipendevano da funzioni dell'host che l'SDK non offriva. La serie chiude quel divario (41beb06, 22/12 22:42 UTC): opzioni a una lettera nelle interfacce a riga di comando, listini e controllo dei costi in `prompt_model`, una `choose()` ricercabile. Poi il registro delle impostazioni: un plugin di piattaforma può dichiarare il proprio blocco `platforms.<name>` come vista in sola lettura, con nomi di variabili d'ambiente e hook di consegna (839f218, 22/12 22:56), mentre `protected_paths()` elenca ora anche ogni archivio che la guardia di scrittura nega, dai token store al vault fino a `state.db` (6d0f6f6, 22/12 23:45). È lavoro di fondamenta: si vede poco, si sente quando un plugin perde dati o li scrive dove non dovrebbe.

## Non si spegne ciò che regge un altro profilo

La correzione più politica della notte riguarda la disinstallazione: un plugin che fa girare il backend di un profilo altrove marca quel profilo, e solo lo spegnimento del plugin cancella il marcatore. Finora disattivarlo o rimuoverlo riusciva comunque, e il profilo restava bloccato finché qualcuno non cancellava il file a mano. Il commit 788fb8d5 (22/12 20:59) rifiuta l'operazione; un secondo passaggio (7c12506, 23/12 00:25) controlla prima ogni copia, link e marcatore. Sempre nella notte, il gateway impara a riavviare tutte le piattaforme di un plugin quando la credenziale ruota (b80e061, 23/12 00:37): una credenziale cambiata non lascia più in giro un processo con quella vecchia.

## Le sette modifiche annunciate: due nelle note, una nella build

@HermesWatcher, account di monitoraggio non ufficiale, annuncia "le prossime sette modifiche": computer use in qualsiasi chat senza flag di avvio, tray delle notifiche ridisegnato, approvazioni che mostrano di più. Due voci trovano riscontro nelle note della canary del 21 dicembre: il tray ridisegnato con badge, stati di lettura e schede pronte per il CMS (PR #172822) e le carte di approvazione che mostrano destinatario e bersaglio reale rifiutando il riuso usa-e-getta. Il computer-use senza flag è un commit vero, 684d060 del 20 dicembre (autore alle 07:56 UTC): non è elencato in nessuna nota, ma `compare` lo dà 86 commit avanti alla stabile v1.0.8 e già dentro le build canary del 21 e del 22. Le "Artifacts" — pagine create in chat da tenere, modificare e condividere con un link — non hanno invece alcun riscontro: né nelle note di rilascio né nei commit che citano artifact, che parlano di artefatti di build e del connettore Artifacts.

## Dove sta la stabile

L'ultima versione stabile resta la v1.0.8, pubblicata il 20 dicembre. La canary del 22 (07:29 UTC) aggiunge Claude Opus 5.6 e Sonnet 5.6 tra i modelli e notifiche di salute dei provider OAuth con aggiornamento in un clic.

Per chi usa Hermes il segnale conta più delle vetrine: il perimetro si allarga dal lato dei plugin, mentre le novità visibili arrivano prima nelle canary. Chi aspetta una release stabile legge commit, non annunci.

---
*Fonti verificate: GitHub API NousResearch/hermes-agent (commit 41beb06, 839f218, 6d0f6f6, c080d34, 788fb8d5, 7c12506, b80e061, 684d060; confronti `compare/v1.0.8...684d060` e con i tag canary del 21 e 22/12; 102 commit tra 22/12 20:00 e 23/12 03:00 UTC; note di rilascio canary.20261221T065238Z-v1.0.8, canary.20261222T064612Z-v1.0.8 e canary.20261220T080916Z-v1.0.8, lette il 23/12/2026; post @HermesWatcher del 23/12/2026 come annuncio di terze parti).*
