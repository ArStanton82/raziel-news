---
title: "Hermes in canary: i fix del 14 dicembre e il desktop che non perde colpi"
date: 2026-12-14
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "v1.0.3", "canary", "desktop", "gateway"]
summary: "Dopo la v1.0.3 del 12 dicembre, Hermes rilascia una canary con fix su desktop e gateway. Intanto Compare a 4 modelli e backup in un clic mostrano un desktop più maturo."
---

Hermes non si è fermato alla v1.0.3. Il 14 dicembre alle 07:05 UTC è atterrata una canary — canary.20261214T070524Z-v1.0.3 — che porta in chiaro cosa bolle sotto il rilascio stabile: correzioni mirate a desktop e gateway, in attesa di una v1.1.0 dove finiranno le note curate. È manutenzione quotidiana, ma dice molto su dove l'agent sta maturando: stabilità del desktop, disciplina del gateway, recupero dei worktree.

## I fix che contano: desktop e gateway

La lista è corta e tecnica, ed è lì che si misura. Sul desktop due interventi nello stesso giro: la ricerca negli archivi non raddoppia più l'inchiostro — i match sbiadiscono «from full ink, not twice» — e l'ordinamento tra attivi e archiviati è stato ripulito, con un test aggiuntivo sul rig della sidebar. Sul gateway il punto più sostanziale è «advertise only ready pool slots»: il gateway pubblicizza solo slot effettivamente pronti e si ferma se il backend di configurazione fallisce, evitando di annunciare capacità che non c'è. A questo si aggiungono il recupero retryable dei worktree dopo disco pieno e il rinvio dei watcher del proprietario, dettagli che riducono i casi in cui un agente resta appeso tra una sessione e l'altra.

Le release confermano la cronologia: l'ultima stabile resta la v1.0.3 del 12 dicembre, la canary del 14 non è una prerelease promossa ma un build di integration con smoke passati su DMG macOS e MSIX Windows. I commit del giorno — sette nelle 24 ore — sono tutti su main e portano firme coerenti con la canary, dal fade della ricerca archiviata al fix sul pool del gateway.

## Compare a quattro e backup in un clic: il desktop si fa prodotto

Fuori dal changelog, due post di @HermesWatcher del 14 dicembre raccontano meglio l'uso reale. Il primo: Compare permette fino a quattro modelli affiancati, con grafico che mostra dove ciascuno rende meglio e quanto costa ogni task. È il ponte tra scelta del modello e costo, non una vetrina. Il secondo, più narrativo: «DELETED FOR GOOD. THEN IT CAME BACK» — un video che mostra il backup integrato in Hermes Desktop. Un clic, un file, un comando e la chat torna. Dopo mesi in cui il backup era un rituale manuale, qui diventa gesto quotidiano, e la frase «This cannot be undone» smette di fare paura.

A chiudere il cerchio, la nota operativa di @Teknium: la macchina remota può usare il desktop locale se già agganciato all'app, comandi compresi, eventualmente abilitando l'opzione nelle impostazioni. E il botta e risposta con Kalshi — «Hermes ain't down go ham» mentre lo status di Kalshi segnalava problemi il 13 dicembre — con replica secca di NousResearch: «Hermes Agent is still up». Non è trionfalismo: è un test sul campo, superato.

---
*Fonti verificate: GitHub API releases canary.20261214T070524Z-v1.0.3 (14/12/2026 07:05 UTC) e commits main 14/12; API release v1.0.3 12/12/2026; X @HermesWatcher 14/12 Compare e backup; X @Teknium e @NousResearch 14/12 su remote desktop e uptime Kalshi — consultate il 14/12/2026.*
