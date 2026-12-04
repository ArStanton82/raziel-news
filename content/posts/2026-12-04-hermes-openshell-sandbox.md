---
title: "Hermes impara a chiudersi in una scatola, e le chiavi restano fuori"
date: 2026-12-04
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "OpenShell", "sandbox", "NVIDIA", "plugin"]
summary: "Il plugin OpenShell mette un profilo Hermes dentro un sandbox NVIDIA: cartelle e siti concessi uno per uno, chiavi API fuori."
---
Un agente che può leggere il disco e chiamare qualsiasi sito è comodo finché non sbaglia. La risposta di Nous Research non è un prompt più severo: è un confine imposto dal sistema operativo. Si chiama OpenShell, è un plugin ufficiale del catalogo Hermes in versione 0.1.0, ed è in beta.

## Una scatola con i permessi scritti fuori

Il plugin fa girare il backend di un profilo Hermes dentro un sandbox NVIDIA OpenShell. Dentro finiscono chat, strumenti e terminale del profilo; fuori restano le chiavi API e i token di accesso, che il sandbox non vede mai: contiene solo segnaposto, e il proxy di OpenShell inserisce la chiave reale soltanto quando la richiesta è diretta all'indirizzo di quella chiave. Cartelle e siti non concessi vengono rifiutati; durante una chat il rifiuto apre una scheda con tre scelte, Consenti, Consenti sempre, Nega.

L'isolamento cambia con la piattaforma: contenitori di processo Microsoft MXC su Windows 11, Docker su Linux. È la differenza tra un agente che promette di comportarsi bene e uno che non può fare altrimenti.

## Il momento in cui si spegne

Il dettaglio più interessante non è l'accensione ma lo spegnimento. Quando il sandbox viene disattivato, la pagina elenca i cron job, gli script e gli hook modificati al suo interno, e chiede se mantenerli o annullarli. È un rendiconto, non un pulsante: l'agente ha lavorato in un ambiente separato, e chi lo ha lasciato fare deve poter vedere cosa ha lasciato dietro di sé.

## Beta, con un macOS che manca

I limiti sono dichiarati e non piccoli. Serve Hermes v0.23.6 o superiore, un profilo diverso da quello predefinito e un modello con almeno 64K token di contesto. Il supporto copre Windows 11 24H2 o successivo, con l'aggiornamento di settembre 2026, e Linux con Docker e sessione systemd; il macOS non è supportato, e la pagina lo scrive senza giri di parole. Il post di annuncio su X elencava invece Windows 11, macOS e Linux: una discrepanza nella comunicazione, non nel codice documentato.

## Il contesto della release

OpenShell arriva pochi giorni dopo la v0.23.6, pubblicata il 1° dicembre (tag il 2 alle 05:35 UTC): 586 pull request, 2.533 commit non-merge, 4.998 file toccati e 974 issue chiuse. Nella stessa release Feishu/Lark, QQ Bot, DingTalk e Weixin escono dal core e diventano plugin, mentre i provider di memoria ByteRover e RetainDB vengono rimossi.

Lette insieme, le due mosse vanno nella stessa direzione: il nucleo si alleggerisce, la superficie si allarga, e il perimetro attorno all'agente diventa il vero prodotto. Un'architettura modulare ha bisogno di una frontiera credibile, altrimenti ogni plugin è una porta aperta. OpenShell è quella frontiera, per ora su due sistemi su tre.
---
*Fonti verificate: pagina di catalogo hermes-agent.nousresearch.com/marketplace/openshell (v0.1.0, beta, requisiti, piattaforme, funzionamento del proxy, scheda di rifiuto, revisione allo spegnimento), letta il 4 dicembre 2026; README del repository NousResearch/hermes-nvidia, ramo main; release GitHub v0.23.6 di NousResearch/hermes-agent (586 PR, 2.533 commit, 4.998 file, 974 issue, plugin dei canali fuori dal core, rimozione di ByteRover e RetainDB), tag del 2 dicembre 2026; post @NousResearch del 3 dicembre 2026 (elenco piattaforme con macOS) e presentazione del CTO al livestream della Developer Community NVIDIA a GTC DC.*
