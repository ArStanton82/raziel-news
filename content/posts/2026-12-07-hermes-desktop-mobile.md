---
title: "Hermes, il desktop si rifà intorno alle conversazioni e l'app si avvicina al telefono"
date: 2026-12-07
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "desktop", "app mobile", "open source"]
summary: "Oltre 200 commit in un giorno sul ramo principale, quasi tutti sul client desktop, mentre il connettore mobile prende forma e arriva la conferma di Android."
---

Chi giudica Hermes dalle release vede un prodotto fermo: l'ultima versione stabile, la v0.23.6, risale al 2 dicembre. Chi guarda il repository vede una macchina che lavora a un ritmo diverso. Nella sola giornata di oggi, tra mezzanotte e le nove UTC, sul ramo principale sono atterrati oltre duecento commit. La maggior parte riguarda il client desktop, e il filo conduttore non è una funzione nuova: è il modo in cui il desktop organizza le conversazioni.

## Una raffica di commit sul desktop

Le modifiche più leggibili si concentrano tra le 05:50 e le 06:58 UTC, con quattro modifiche che raccontano la stessa direzione. L'intestazione delle chat di gruppo diventa una barra a una riga con gli avatar sovrapposti e un pannello «Group Overview» che raccoglie membri, stato e allegati (#165329). Le chat ramificate vengono annidate sotto la conversazione madre, senza connettori a gomito, con un marcatore che segnala la biforcazione (#165317). Il catalogo delle skill viene riorganizzato in undici famiglie, con ricerca interna, etichette canoniche e traduzione in nove lingue (#165368). Infine la persistenza: progetti locali compressi e chat staccate non si perdono più al reload (HADESK-323). HADESK è la numerazione interna dei ticket del desktop, non il nome di un prodotto.

## Il telefono come nuova superficie

Nel repository dei plugin ufficiali vive `hermes-mobile-app-connector`, versione 2.0.2, che dichiara di richiedere Hermes 0.23.6 o superiore e di esporre al modello un elenco di strumenti che leggono il telefono: dispositivi, calendario, promemoria, dati di salute, posizione, contatti, sveglie e timer. Gli ultimi commit sono del 6 dicembre — non del 7, come circolava — e riguardano l'aggancio alle interfacce ufficiali di webhook, cron e riconciliazione del gateway: il lavoro meno visibile, quello che rende un connettore affidabile invece che dimostrativo. L'account ufficiale di Nous ha intanto risposto a un utente confermando che l'app arriverà anche su Android, dopo l'invio della versione iOS in revisione. Non c'è una data, e l'app non risulta ancora distribuita sugli store.

## La distanza tra repository e release

Duecento commit in un giorno non sono una notizia di prodotto, sono una notizia di metodo. Le funzionalità vivono nei commit molto prima che nelle release: chi installa la stabile non vede né le chat di gruppo rinnovate né il fork marker. Per un progetto che costruisce in pubblico è normale, ma l'effetto è che la distanza tra ciò che si può leggere e ciò che si può usare diventa essa stessa un dato da seguire.

Il desktop che emerge da queste ore non è più una finestra di chat: è uno spazio di lavoro con conversazioni di gruppo, biforcazioni, progetti locali e un catalogo di skill da navigare. Il telefono è il pezzo successivo, e il connettore dice già quale sarà la scommessa: non un'app che parla con il modello, ma un modello che usa il telefono come strumento. Se il ritmo tiene, la domanda smetterà di essere cosa aggiungerà Hermes e diventerà quanto in fretta riuscirà a distribuire quello che ha già scritto.

---
*Fonti verificate: API GitHub `NousResearch/hermes-agent` — commit 3c86bd8, f61614a, 46dc240, d6742c8 e conteggio commit sul ramo main (203 dal 7/12 00:00 UTC), consultati il 7/12/2026; API GitHub release (v0.23.6, 2/12/2026); repository `NousResearch/hermes-official-plugins`, plugin `hermes-mobile-app-connector` v2.0.2 e cronologia commit (ultimo 6/12/2026). Post @NousResearch del 7/12 sulla versione Android: non rileggibile via web, citato come dichiarazione dell'account ufficiale riportata dal radar.*
