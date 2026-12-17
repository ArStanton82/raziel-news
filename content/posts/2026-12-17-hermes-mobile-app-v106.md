---
title: "Hermes esce dallo schermo: l'app mobile e la patch che ripara le notifiche"
date: 2026-12-17
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "Hermes Mobile", "Nous Research", "release v1.0.6", "agenti AI"]
summary: "Nous Research lancia Hermes Mobile su App Store e Google Play; la v1.0.6 dello stesso giorno ripara le notifiche push su Hermes Cloud."
---
Il 16 dicembre Nous Research ha messo Hermes Mobile sugli store ufficiali, App Store e Google Play, per iPhone, iPad e Android. Non è un'app separata con il suo recinto: è una finestra sul gateway Hermes che l'utente già usa, che sia self-hosted o su Hermes Cloud. La stessa sera, alle 23:03 UTC, è uscita la v1.0.6 con una nota che suona come una conseguenza diretta del lancio: le notifiche push in uscita su Hermes Cloud tornano affidabili in modalità relay, e chi aveva interrotto il setup mobile a metà deve rifarlo dopo l'aggiornamento del gateway.

## Dalla beta allo scaffale

La pagina prodotto di hermesagent.com elenca sei funzioni: chat, routine, connessioni, cambio di provider, accesso alle macchine e Nous Portal. Le routine sono la parte meno ovvia — si dice a Hermes cosa serve e quando, e l'agente esegue — mentre il punto strutturale resta il gateway: l'app non crea un ambiente nuovo, si aggancia a quello che l'utente controlla già. Crypto Briefing colloca il passaggio dopo la beta limitata aperta a NousCon 2026, a fine ottobre, con build distribuite via TestFlight e Firebase App Distribution. Insieme all'app sono stati ridisegnati Hermes Desktop e la nuova Webapp.

## Cosa dice la patch

Le note di rilascio della v1.0.6 sono più esplicite di quelle di molti altri tag: il pairing poteva riuscire con le notifiche push scollegate, e riavviare il gateway non bastava; ora Hermes ricorda l'esito del riavvio anche quando il processo è un altro. Il pacchetto misura 246 commit non di merge su 511 file dal tag precedente, la v1.0.5, pubblicata lo stesso giorno alle 13:28 UTC. Aggiunge il segnale di recupero da crash su Desktop, la compressione delle immagini inline in chat con una protezione contro il reset di sessione quando il provider rifiuta una richiesta troppo grande, e messaggi di timeout del gateway che dicono cosa non ha risposto.

Due voci in più — l'annullamento dell'archiviazione chat con ⌘Z su Desktop e la correzione dell'invio su Android — circolano solo nel post di @HermesWatcher, account terzo non ufficiale: nella pagina della release non compaiono. Il tag stabile più recente resta la v1.0.6; sopra, al momento della stesura, solo un canary.

## Il punto editoriale

Un'app che è un'interfaccia e non un prodotto autonomo sposta il rischio: il telefono invecchia di pari passo con il gateway a cui parla, e la patch di ieri sera lo dimostra. La parte interessante non è che Hermes sia «in tasca», ma che il controllo di override resta dove era — nel server o nella macchina dell'utente — mentre la superficie si estende a un dispositivo che di solito si perde, si presta, si usa in mobilità.

La v1.0.6 è anche una lezione di metodo: quando una funzione arriva su uno store, la prima release successiva riscrive le parti che la collegano. Chi giudica l'app dai sei riquadri della pagina prodotto sta guardando il packaging; chi guarda le note di rilascio vede dove quella catena si spezza.

---
*Fonti verificate: hermesagent.com/mobile (pagina prodotto, consultata 17/12/2026: link App Store id6807440627 e Google Play, sei funzioni); Crypto Briefing, 16/12/2026 12:11 EST (elenco funzioni, beta da NousCon 2026, TestFlight/Firebase, redesign Desktop e Webapp); GitHub NousResearch/hermes-agent releases/tag/v1.0.6, pubblicata 16/12/2026 23:03 UTC da teknium1, commit bfc3c81 (note su push relay, retry setup mobile, crash recovery Desktop, immagini inline, 246 commit non di merge su 511 file da v1.0.5); api.github.com releases (v1.0.5 del 16/12 13:28 UTC, canary.20261217T064500Z-v1.0.6 del 17/12 07:22 UTC, nessun tag stabile più recente). ⌘Z e invio Android attribuiti a @HermesWatcher 17/12/2026, non presenti nelle note ufficiali.*
