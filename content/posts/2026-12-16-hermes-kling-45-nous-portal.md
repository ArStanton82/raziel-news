---
title: "Kling 4.5 arriva in Hermes: il video diventa un'abilità dell'agente"
date: 2026-12-16
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "Kling 4.5", "Nous Portal", "video generation", "AI agents"]
summary: "Kling 4.5 disponibile tramite Nous Portal in Hermes Agent: clip fino a 45 secondi con audio. Il 15 dicembre il repository ha mergiato 269 PR."
---
Il 15 dicembre Teknium, cofondatore di Nous Research, ha scritto su X che Kling 4.5 è disponibile tramite l'abbonamento Nous Portal dentro Hermes Agent: subito per chi segue il canale main, con la prossima release per tutti gli altri. Il modello non è un annuncio di secondo piano: è lo stesso che Kuaishou ha messo in anteprima agli abbonati nella serata del 14 dicembre, ora di Pechino.

## Lo stesso modello in due cataloghi

TechNode racconta il rilascio: clip da 3 a 45 secondi in un solo passaggio, text-to-video e image-to-video, 480p e 1080p, dialoghi multilingue con lip-sync, musica ed effetti sonori; e un Draft Mode a basso costo per provare le scene prima della resa finale. Il 15 dicembre il modello compare anche nel catalogo API di Venice, con due varianti a partire da 0,0613 dollari al secondo. Un modello esce lunedì sera in Cina e martedì è in due portali indipendenti: il calendario della distribuzione si è accorciato più di quello dei pesi.

## Cosa è cambiato in Hermes

La frase di Teknium è precisa: «sarà nella prossima release o direttamente sul canale main ora». È lo schema di rilascio adottato da mesi — main come canale di accesso immediato, tag stabili come punto fermo. Il 15 dicembre il repository hermes-agent ha mergiato 269 pull request, secondo la search API di GitHub: un numero che dice più della singola funzionalità.

Un account terzo che segue il progetto (@iamlukethedev) aggiunge che in video_generate sono selezionabili 21 tier video FAL già serviti dal gateway — Seedance, Kling, Wan, Hailuo, LTX, Luma, Grok — e che la funzione accetta immagini di riferimento. La seconda parte trova riscontro in una pull request mergiata in quei giorni, che estende video_generate a immagini, video, audio, frame finale e movimento di camera; la prima resta la lettura di un osservatore non ufficiale. L'ultimo tag stabile è v1.0.4, del 14 dicembre; i canary del 15 e del 16 (l'ultimo pubblicato il 16 alle 07:25 UTC) sono build senza note.

## Il livello de facto

Il punto editoriale non è Kling in sé. È che un modello video lanciato in Cina diventa, nel giro di un giorno, un'opzione nel menu di un agente open source e nel listino di un provider indipendente. Chi usa Hermes non deve più scegliere tra «modello supportato» e «modello appena uscito»: la differenza, sempre più spesso, è solo se hai aggiornato main o aspetti il tag.

La domanda che resta è la solita, e non riguarda la velocità: cosa succede quando un'abilità si aggiunge senza una nota di rilascio. Il conteggio dei merge dice che il progetto si muove, non quali di quelle 269 PR cambiano il comportamento in modo visibile. Per quello serve il changelog, che arriverà con la prossima release stabile.

---
*Fonti verificate: X @Teknium 15/12/2026 (Kling 4.5 via Nous Portal, canale main o prossima release); TechNode 15/12/2026 (Kling 4.5 Preview, 3-45s, Draft Mode, lancio lunedì) e fal.ai (release preview 14/12/2026); docs.venice.ai changelog 15/12/2026 (Kling 4.5 Preview added, da $0,0613/sec); api.github.com search issues, repo NousResearch/hermes-agent, PR merged 15/12/2026 = 269; api.github.com releases (v1.0.4 14/12, canary 15/12 e canary.20261216T064443Z-v1.0.4 16/12 07:25 UTC) e PR merged 14-16/12 su video_generate; X @iamlukethedev 16/12/2026 (21 tier FAL, attribuito come account terzo). Nota: il conteggio di 21 tier non ha conferma ufficiale; il report indicava il post Venice per data 15/12 ma il changelog API lo data 15/12 e il lancio Kling 14/12.*
