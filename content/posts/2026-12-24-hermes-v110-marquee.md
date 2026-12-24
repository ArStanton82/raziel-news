---
title: "Hermes 1.1.0 è la Marquee Release: video, più computer e l'SDK in beta"
date: 2026-12-24
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "rilasci", "plugin", "computer-use", "video"]
summary: "Il tag v1.1.0 è uscito il 23 dicembre: video direzionabili, un agente su più macchine e l'SDK Python dei plugin in beta. Ma è anche un'operazione di documentazione."
---

Il tag v1.1.0 di Hermes Agent è stato pubblicato su GitHub il 23 dicembre alle 20:36 UTC: Marquee Release. Sulla pagina, il conteggio che accompagna la release dice più della vetrina: dal v1.0.0 a oggi circa 9.880 commit, circa 2.250 pull request unite, 12.850 file toccati, 810 issue chiuse e oltre 850 contributori. La 1.1 non inventa un prodotto nuovo: mette in fila e documenta la serie 1.0.1–1.0.8.

## Il video che si dirige

La funzione di punta è il video. Si parte dalle immagini di una persona, di un oggetto o di un luogo e si chiede un clip che li contenga; si può anche modificare un girato esistente, sostituendo un soggetto, cambiando stile o allungando il finale. Il selettore FAL passa da 21 a 49 modelli — tra i nomi nuovi Seedance 2.6, Muse Video 2, Kling 4.5 Preview e HappyWan — e cambia il tipo di materiale che si può allegare: 21 modelli accettano immagini di riferimento, 16 clip, 13 audio, con storyboard fino a sei inquadrature. La canalizzazione richiede una chiave FAL propria; secondo AlphaSignal, in alternativa, un abbonamento Nous a pagamento.

## Un agente, tutti i computer

Il secondo filone tocca un problema pratico più che spettacolare: finora un agente viveva dove lo si installava. Con `hermes machines add devbox user@host` si salva una macchina SSH con un nome, e da quella stessa chat l'agente può eseguire comandi e modificare file. Quando un agente remoto o su Hermes Cloud allunga la mano verso il computer davanti a cui si è seduti, compare una scheda di approvazione: nulla parte senza consenso. Nella stessa release arriva anche la condivisione di un progetto tra agenti sulla stessa macchina.

## L'SDK e la voce

Il Plugin SDK è l'altra promessa: un pacchetto Python, `hermes_sdk`, in beta. Qui la documentazione è esplicita e va citata: l'SDK richiede Hermes v1.1.0 o successivo. È un modo elegante di dire che la beta è il prezzo per essere in largo anticipo. Sul fronte voce, il Voice Chat della versione desktop corre su quattro voci live — GPT-Live, Grok Voice, Gemini Live ed ElevenLabs Realtime — e le note promettono risposte in uno o due secondi. Nessun benchmark pubblicato accompagna «computer use più veloce»: c'è il confronto con quello di prima, non una misura.

## Dove sta, adesso

La release è uscita ma non è ancora tutto fuori: Teknium, il 24 dicembre alle 02:26 UTC, ha scritto che l'aggiornamento dell'app mobile è «approvato ma non ancora pubblicato» e ha rimandato al giorno dopo. Sul repository, la linea 1.1 continua intanto con una canary intitolata alla stessa versione (tag `canary.20261224T064601Z-v1.1.0`, 07:22 UTC); nessuna 1.1.1 stabile.

La Marquee Release è un catalogo più che un colpo di scena. Ma i cataloghi contano: chi adotta Hermes sa ora cosa c'è dentro il numero, e l'SDK in beta è la parte da tenere d'occhio, perché il perimetro dei plugin è quello che decide cosa l'agente potrà fare l'anno prossimo.

---
*Fonti verificate: GitHub API NousResearch/hermes-agent — `releases/tags/v1.1.0` (published_at 2026-12-23T20:36:48Z; note di rilascio con i conteggi e le funzioni citate) e `releases?per_page=8` (canary.20261224T064601Z-v1.1.0, 2026-12-24T07:22:15Z), letti il 24/12/2026; post @NousResearch del 23/12/2026; post @Teknium del 24/12/2026; alphasignal.ai, 23-24/12/2026 (requisito dell'abbonamento per il video); nousresearch.com, comunicato del 23/12/2026.*
