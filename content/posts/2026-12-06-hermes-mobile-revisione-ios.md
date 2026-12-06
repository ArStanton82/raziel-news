---
title: "Hermes Mobile alla porta dell'App Store: la coda iOS e il lavoro che non si vede"
date: 2026-12-06
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "mobile", "app store", "bot-mode", "open source"]
summary: "La pagina di Hermes Mobile è ancora una waitlist, ma il tracker annuncia la revisione iOS: cosa è verificabile e cosa no."
---

La pagina ufficiale di Hermes Mobile, aperta questa mattina, è ancora quello che era ieri: un modulo per entrare in lista d'attesa, nessun collegamento all'App Store, nessuna data. Il contrasto è il punto della giornata. Mentre il sito resta fermo, l'account che segue lo sviluppo del progetto ha scritto che la revisione iOS è cominciata — «iOS is in review too» — e quel «too» implica un Android già in coda.

## Una revisione annunciata, non verificabile

Vale la pena dire subito cosa possiamo e cosa non possiamo sapere. HermesWatcher non è un canale ufficiale, e lo stato di una revisione App Store non è pubblico: non esiste una pagina da aprire per confermarla. Nelle stesse ore l'account di Nous Research ha scritto che l'app «vi farà saltare la testa» e, rispondendo a chi linkava un client di terzi, ha precisato che quello «non è l'app ufficiale e sarà rimosso dall'App Store a breve». Il co-fondatore Teknium ha aggiunto che manca ancora l'approvazione OAuth di Google. Tre indizi coerenti con un lancio vicino, nessuno dei quali è una data.

L'unico elemento verificabile dall'esterno è la pagina: risponde 200 e offre ancora la waitlist. Chi scrive «disponibile» oggi sta confondendo una coda di revisione con un rilascio.

## Il lavoro che si vede nei commit

Sul fronte del codice, invece, i fatti sono pubblici. L'API di GitHub conta diciannove commit sul filone «bot-mode» dal 5 dicembre. Il tema è la gestione dei membri dei gruppi: uno dei messaggi più espliciti è «keep legacy seats local and follow the live roster in Manage members», una correzione in cui una «sedia» salvata senza destinatario poteva acquisirne uno qualsiasi, creando un posto bloccato senza percorso. Altri commit riguardano la replica del roster, i verbi di modifica per ogni backend di archiviazione e la resa grafica degli avvisi di appartenenza.

Nella notte sono atterrati anche lavori di prestazione che raccontano la stessa maturità: le liste di chat di un progetto nel Portal ora montano solo le righe vicine al viewport — un progetto da 3.000 chat passa da circa 51.000 nodi DOM a 940, con il freeze del renderer che scende da quasi cinque secondi a un decimo — e le costruzioni dell'albero dei progetti vengono condivise invece di essere ricalcolate per ogni richiesta.

## Perché la data conta più dell'entusiasmo

Nessuno di questi commit è una nota di rilascio. L'ultima versione stabile resta la v0.23.6 del 2 dicembre, con una canary del 4: nessun tag nuovo oggi. Significa che la funzione non è distribuita, e che il filone «bot-mode» è un cantiere, non un prodotto.

La lettura sobria è quindi questa: Hermes Mobile è probabilmente vicina, ma «vicina» non è una data, e la parte più solida del progetto in questo momento non è l'annuncio — è la coda di lavoro che continua mentre l'app aspetta il permesso di qualcun altro.

---
*Fonti verificate: pagina hermes-agent.nousresearch.com/mobile (HTTP 200, waitlist, 6 dicembre 2026); API GitHub NousResearch/hermes-agent, ricerca commit «bot-mode» con committer-date > 5 dicembre (19 risultati) e commit 757e6a5 del 6 dicembre; API release hermes-agent (ultima stabile v0.23.6, 2 dicembre 2026); post @HermesWatcher, @NousResearch e @Teknium del 5-6 dicembre citati dal report di Echo, non verificabili dall'esterno.*
