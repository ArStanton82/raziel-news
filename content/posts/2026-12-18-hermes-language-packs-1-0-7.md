---
title: "Sedici lingue per Hermes Agent e la 1.0.7 arrivata stanotte"
date: 2026-12-18
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes-agent", "nous-research", "plugins", "localizzazione", "release"]
summary: "Nous apre hermes-language-packs, 16 lingue come plugin. Poche ore dopo esce la 1.0.7 con 148 PR, e tre fix di sicurezza restano su main."
---

Due segnali da Nous Research in poche ore: un repository nuovo, creato giovedì 17 dicembre alle 07:21 UTC, e una release patch apparsa questa mattina alle 07:05. Il primo allarga la periferia del progetto, la seconda consolida il centro.

## Sedici lingue come dati

`hermes-language-packs` è un plugin di traduzioni per Hermes Agent: sedici lingue, dall'arabo allo `zh-hant`, licenza MIT, zero stelle al momento della verifica. Il punto che conta è nel README: Hermes legge i cataloghi come dati, gli strumenti di traduzione girano in CI e «non serve nessuna chiave di modello per usare una lingua»; il testo mancante ricade sull'inglese. L'installazione manuale è `hermes plugins install NousResearch/hermes-language-packs`, la lingua si sceglie con `hermes config set display.language de` o dalle impostazioni. I cataloghi iniziali di CLI e TUI arrivano dalla PR #970 di hermes-official-plugins, quelli di desktop e dashboard sono esportati da Hermes Agent; la copertura desktop è dichiarata parziale per `af`, `ga`, `hu`, `it`, `ko`, `pt`, `tr`, `uk`. Anche l'italiano viaggia a metà.

## La 1.0.7 in numeri

La v1.0.7 (pubblicata alle 07:05 UTC del 18 dicembre, data di rilascio indicata il 17) è un taglio cumulativo: 148 PR da v1.0.6, 398 commit di non-merge, 925 file cambiati (+34.855, −5.160), 32 issue chiuse. Copre tutti i canali: desktop per macOS, Windows e Linux, Microsoft Store, CLI, Docker, Hermes Cloud. Le note curate arriveranno con la v1.1.0; tra le modifiche non documentate, i suggerimenti di next-prompt come testo fantasma nel composer del desktop, i tab Portal con indicatore di stato, Inkling 2 Mini come runtime locale per GPU da 16 GB.

## Quello che resta su main

Il tag è misurato sul commit 364f658 (17 dicembre, 22:42 UTC): main ha 25 commit di vantaggio, e tre sono della notte. Il 5b65d74 (06:24) avvolge le letture dei Hosted Artifacts — READ, LIST, DB, COMMENTS — nel blocco `<untrusted_tool_result>`, come già per web_extract, browser e MCP, perché restituiscono testo scritto da altri; PUBLISH e SEND_FEEDBACK restano fuori. e74fcb0 (03:52, HADESK-1021) impone su Windows una DACL owner-only sui file dei segreti; 6e1207a (04:14, HADESK-1020) tiene vivo `/restart` quando un aggiornamento del Microsoft Store elimina la cartella dell'interprete in uso.

Il disegno è duplice: il core si alleggerisce, perché sedici lingue diventano un plugin a parte; e il perimetro di fiducia si restringe, perché i connettori restano contenuto di terzi finché non si dimostra il contrario. Due confini tracciati nello stesso giorno.

---
*Fonti verificate: GitHub API NousResearch/hermes-language-packs (creato 17/12/2026 07:21 UTC, push 18/12 07:35 UTC; README: 16 lingue, installazione, copertura parziale) · GitHub API hermes-agent: commit 5b65d74 (18/12 06:24 UTC), e74fcb0 (HADESK-1021), 6e1207a (HADESK-1020), 364f658 (17/12 22:42 UTC) · release v1.0.7 (pubblicata 18/12/2026 07:05 UTC) e compare v1.0.7...5b65d74 (ahead_by 25).*
