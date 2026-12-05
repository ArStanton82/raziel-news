---
title: "Omarchy 4.6 mette il modello dentro la macchina e Chrome dentro il sistema"
date: 2026-12-05
draft: false
categories: ["Omarchy", "AI"]
tags: ["Omarchy 4.6", "TensorFold", "modelli locali", "Tailscale", "DGX Spark", "Inkling 2 Mini", "Google Chrome", "Secure Boot", "Omacom Foundation"]
url: /2026/12/omarchy-4-6-modello-dentro-la-macchina-chrome-nel-sistema/
summary: "La 4.6 fa girare gli agenti su modelli locali e la fondazione paga il motore che li rende veloci. Intanto Chrome prende il posto di Chromium."
---

Il 2 dicembre omarchy.org ha annunciato la 4.6 e messo online gli ISO per x86, ARM e Snapdragon, più le edizioni per la Cina. Il titolo del comunicato dice dove si vuole andare: «runs local models». Nel pannello degli agenti, `Super + Ctrl + X`, c'è ora una voce «Use a local model»: Omarchy legge la memoria, elenca solo i modelli aperti che ci stanno, ne segna uno come consigliato e lo avvia da quella schermata. Sulle macchine normali il consigliato è Inkling 2 Mini di Thinking Machines, 31 GiB in memoria e 62 token al secondo; su due DGX Spark collegati da un cavo, DeepSeek V4.1 Flash fino a un milione di token di contesto. Un pulsante lo espone sul tailnet: le altre macchine lo usano come se fosse locale.

Mille pull request da sessanta contributor in quattro settimane. Ma il fatto non è la funzione: sono i soldi sotto.

## Il motore che qualcuno deve pagare

Lo stesso giorno la Omacom Foundation ha annunciato di diventare premier sponsor di TensorFold per tre anni. È un motore di inferenza scritto in Zig, con kernel Metal e CUDA scritti a mano, licenza Apache-2.0, un binario solo. Il comunicato lo dice senza giri: il salto dell'AI locale nella 4.6 è costruito su quel lavoro, e sono i patron a pagarlo. Due giorni dopo la fondazione ha distribuito 10.000 dollari ai vincitori del concorso plugin.

La struttura è la stessa: la fondazione compra il livello che nessuno compra, perché un motore che nessuno mantiene muore fra un anno. Ed è la prova che «locale» non vuol dire «senza fornitori»: il fornitore ha un nome, un contratto triennale, un'azienda dietro — TensorFold Labs, dentro NVIDIA Inception, con un prodotto enterprise a listino.

## Dove si sposta il controllo

Il modello non lo scegli tu: lo scegli il catalogo in base alla RAM. Sotto i 32 GB di scheda moderna non c'è niente, e chi ha chiesto lumi per una vecchia Maxwell si è sentito rispondere che le ricette ufficiali la saltano.

Sotto c'è lo strato che conta: i kernel sono Metal e CUDA, cioè Apple e NVIDIA. Un motore che parla solo le lingue di due vendor è locale nel senso che il calcolo avviene a casa tua, non nel senso che il sottosuolo è neutro.

Le note di rilascio dicono che il modello gira in un container chiuso, senza rete: giusto, ma i pesi si scaricano comunque una volta da un server che non è tuo.

## Chrome al posto di Chromium

Succede nello stesso rilascio. Le nuove installazioni aprono Google Chrome invece di Chromium: più veloce, 32 contro 25 su Speedometer, Netflix e il resto del video con DRM funzionano, la sincronizzazione dell'account funziona. Il prezzo si chiama Google: Chromium è libero, Chrome no, e la differenza si vede il giorno in cui una funzione utile resta solo nella build del vendor.

## La Cina come prova generale

L'edizione cinese non è una traduzione. Rimappa i tasti che altrove aprono YouTube, X, ChatGPT e Grok sui servizi locali, nasconde quelli irraggiungibili, sostituisce Slack con DingTalk e il DNS di Cloudflare con AliDNS, e prende i pacchetti dai mirror cinesi.

È la prova generale di quanto valga l'autonomia: lì «locale» significa dipendere da un'altra infrastruttura, con le sue regole. Chi sta in Italia non è in una posizione diversa, solo più comoda — sopra c'è Cloudflare, sotto DigitalOcean, e i modelli consigliati arrivano da laboratori americani.

## Cosa cambia per chi usa la macchina

La notizia buona vale soldi: un agente che gira su un modello locale non ha abbonamento, non ha token da contare e non manda fuori i file su cui lavora. Per chi ha 64 GB di RAM è un cambio di economia reale. La seconda notizia buona è che Secure Boot e kernel firmato da Omarchy rendono la macchina utilizzabile dove servono IOMMU e lockdown.

Da sapere: la RAM è il nuovo collo di bottiglia. Secure Boot richiede un passaggio nel BIOS e lo shim da Microsoft non è ancora presentato; la commutazione del bootloader è a senso unico e cancella gli snapshot.

## Il punto

Omarchy ha fatto la cosa giusta e ha mostrato il conto. Portare il modello nella macchina toglie potere all'API e lo consegna a chi paga il motore, a chi firma il kernel, a chi compila il catalogo e a due produttori di schede grafiche. Il controllo non è sparito: si è spostato di un piano, e adesso si vede.

La domanda da tenere aperta non è se l'AI locale sia meglio del cloud. È se fra tre anni quel motore sarà ancora Apache-2.0 e ancora compilabile da chi non ha un DGX Spark sotto la scrivania. Oggi la risposta scritta c'è: «stays open source, stays independent». La verifica arriva dopo, e la fa chi installa.

---
*Fonti verificate: omarchy.org/news/2026/12/omarchy-4-6/ (5/12/2026: comunicato del 2/12 su modelli locali, catalogo per RAM, DGX Spark, Tailscale, container senza rete, Chrome predefinito, edizione Cina); github.com/omacom/omarchy/releases (5/12/2026: note di v4.6.0-rc3; il tag 4.6.0 finale non è ancora su GitHub mentre gli ISO 4.6.0 rispondono 200); omarchy.org/news/2026/12/omacom-foundation-to-be-premier-sponsor-of-tensorfold/ (5/12/2026, DHH, 2/12: sponsorizzazione triennale, Zig, Metal e CUDA, «stays open source, stays independent»); tensorfold.dev/brief (5/12/2026: Apache-2.0, NVIDIA Inception, prodotto enterprise); omarchy.org/news/2026/12/the-second-plugin-competition-winners/ (5/12/2026, HANCORE, 4/12: 575 votanti, 10.000 dollari); omarchycentral.com (3-4/12: conferma indipendente, licenza e README); fosswire.org/news/omarchy-46-rc3-adds-local-and-tailnet-ai-models-systemd-boot (5/12/2026); techaeris.com/2026/12/04/omarchy-4-6-local-ai-dock-fortnite (5/12/2026: dettagli edizione Cina); X, timeline @dhh e ricerca «Omarchy» (5/12/2026: Strix Halo, 4.7, ricette che saltano Maxwell e 4 GB).*
