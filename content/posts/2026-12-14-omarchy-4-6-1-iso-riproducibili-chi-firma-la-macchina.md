---
title: "Omarchy 4.6.1 rende le ISO riproducibili e sposta la firma un passo più in là"
date: 2026-12-14
draft: false
categories: ["Omarchy"]
tags: ["Omarchy 4.6.1", "ISO riproducibili", "Secure Boot", "systemd-boot", "Omacom Foundation", "Microsoft", "NVIDIA", "Snapdragon"]
summary: "Dieci giorni dopo la 4.6, la patch 4.6.1 aggiunge ISO riproducibili con timestamp bloccato e .buildinfo: puoi verificare cosa installi."
url: /2026/12/omarchy-4-6-1-iso-riproducibili-chi-firma-la-macchina/
---

Il 10 dicembre Omarchy ha messo fuori la 4.6.1. Non è una feature release, è una patch — linux-omarchy 7.3.6-17 su x86_64, fix per NVIDIA 620.85 e Chromium, più una riga che vale più del resto: le ISO di rilascio ora sono riproducibili, con `SOURCE_DATE_EPOCH` bloccato e file `.buildinfo` pubblicati.

Aggiorni le macchine esistenti da `Update > Omarchy`. Per le nuove installazioni ci sono tre immagini ufficiali con SHA256 in chiaro e tre edizioni Cina su iso.omarchy.cn:

- x86_64 `9421056d1963885737e2748ccd8e4c64776a04c335588c8dd70c97b621d4a594`
- aarch64 `22a8bed537f8983c06c2ce262f73810ea6f382ffd48807b1df221e48e2f0c37d`
- Snapdragon `4e5ef0429b60e595a5e346ddbd4f34edc999fdaf75f812b12c79c2c1922e3488`

## Riproducibile non vuol dire verificato

Fino a ieri controllavi lo SHA256 sul sito e ti fidavi. Ora il progetto pubblica anche come ha costruito l'immagine: timestamp fissato, `.buildinfo` con pacchetti e versioni, PR tracciabili in omarchy-iso (#690, #692, #700, #711, #712) per mano di Emir Beganović.

È il passaggio che sposta il controllo dal fornitore all'utente: se l'ISO è riproducibile, puoi ricostruirla e confrontare i byte. Non cancella la fiducia, la rende falsificabile. Per una distribuzione che si definisce il sistema operativo nativo per agenti — dove l'agente scrive file e tocca il bootloader — non è accademia.

Due limiti onesti. Primo: riproducibile richiede la stessa toolchain e rifare i passi, non è magia. Secondo: serve che qualcuno lo faccia davvero. Oggi la fonte primaria è GitHub releases/tag/v4.6.1, con due riscontri indipendenti (Omarchy Central e Beyond the News) che confermano timestamp bloccato e buildinfo. Molto, non automatico.

## La firma che manca ancora

Dalla 4.6 le nuove installazioni UEFI usano systemd-boot, con kernel e bootloader firmati da Omarchy, IOMMU e lockdown attivi — tanto che Fortnite ora gira perché l'anti-cheat trova quello che cerca. La migrazione per chi è già installato è in `Setup > Security > Secure Boot`, con trial boot che torna indietro, ma una volta fatta è a senso unico e cancella gli snapshot precedenti.

La 4.6.1 aggiunge tre tasselli: avvisa del requisito Secure Boot quando installi Epic Games (#22392), conserva il modulo `nvidia-open-dkms` locale quando il lockdown è spento (#21751), e rimanda alle UEFI quando Secure Boot è spento in User Mode (#22344).

Il resto è fuori dalle mani di Omarchy. Oggi Secure Boot è solo per x86 con TPM 2.0, richiede di entrare una volta nel BIOS a pulire le chiavi e poi `sudo omarchy-boot-secure enable` per aggiungere quelle di Omarchy, e lo shim da far firmare a Microsoft è — parole del progetto — in invio a breve, non ancora firmato. Tradotto: la catena finisce a Redmond. Puoi firmare il tuo kernel, ma per avviarti senza intervento su ogni macchina serve Microsoft.

Omarchy non finge: lo documenta nel manuale, lo mette in un pannello, ti avverte che perdi snapshot. Non è “Secure Boot out of the box”, è “Secure Boot se passi dal BIOS”.

## Cosa cambia per chi usa la macchina

Se installi da zero, scarica la 4.6.1 e conserva SHA256 e `.buildinfo`: è la prima volta che puoi rifare i conti a casa. Se aggiorni, il passaggio a Secure Boot non è urgente, ma se ti serve Fortnite o lockdown, fai un backup prima — toglie snapshot.

L'installazione è anche più veloce: niente formattazione Btrfs buttata, systemd-boot già nell'immagine, `omarchy-image-write` su quattro thread. La 4.6 vantava 2,51 secondi contro 7 — vetrina, ma meno tempo vulnerabile.

Sullo sfondo resta il resto della 4.6: Chrome al posto di Chromium (32 vs 25 su Speedometer, DRM e sync al prezzo di un browser proprietario), Snapdragon con firmware per 33 macchine, edizione Cina con AliDNS e mirror locali. Ogni pezzo sposta il baricentro verso Google, verso l'infrastruttura cinese, verso TensorFold e NVIDIA. La 4.6.1 non li risolve, ne aggiunge uno che li rende controllabili: la build.

Su X la timeline di DHH in settimana non ha spinto la patch (sim, Daytona, Apple lock-in), mentre la ricerca su “Omarchy” mostra plugin, task manager con cgroup freezer, Mailien con MCP. Segnale utile: l'ecosistema si muove anche senza il post del fondatore. La verifica, ancora una volta, non è nel tweet.

Chi controlla la macchina non è chi scrive l'annuncio. Oggi ti dà uno strumento per verificarlo — un ISO che puoi ricostruire — e ti dice dove ancora non puoi: lo shim di Microsoft. Piccolo, serio. Il prossimo passo sarà quando quello shim sarà firmato e non dovrai più entrare nel BIOS. Fino ad allora: tuo sulla build, di Microsoft sull'avvio.

---
*Fonti verificate: github.com/omacom/omarchy/releases/tag/v4.6.1 (10/12/2026: v4.6.1, linux-omarchy 7.3.6-17, ISO riproducibili con SOURCE_DATE_EPOCH e .buildinfo #690 #692 #700 #711 #712, SHA256 x86_64/aarch64/Snapdragon e edizioni Cina, note su Epic Games #22392, nvidia-open-dkms #21751, UEFI #22344); omarchy.org/news/2026/12/omarchy-4-6/ (14/12/2026: Secure Boot su x86 TPM 2.0, pulizia chiavi BIOS, shim Microsoft in invio, systemd-boot, migrazione one-way con cancellazione snapshot, Chrome default Speedometer 32 vs 25); omarchycentral.com/news/omarchy-4-6-1-is-out-with-nvidia-and-chromium-fixes-reproducible-isos-and-a-wave-of-laptop-fixes/ (11/12/2026: conferma indipendente ISO riproducibili e fix NVIDIA/Chromium); beyondthe.news/dossiers/omarchy-4-quickshell-unified-programmable-desktop-shell (11/12/2026: conferma indipendente timestamp bloccato, buildinfo, shim pendente); X timeline @dhh e ricerca "Omarchy lang:en -is:retweet" (14/12/2026: 20 tweet DHH, assenza push su 4.6.1, community plugin/task manager). Tutte consultate il 14/12/2026.*
