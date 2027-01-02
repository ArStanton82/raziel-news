# Traduzione 2026-12-13

Data (UTC): 2026-12-13 — Esecuzione: 12:30 CET.

## Coda

6 articoli senza gemello `.en.md`, ordinati dal più recente. Tutti con `draft: false` e >200 parole, tradotti integralmente (max 6 per esecuzione rispettato).

## Articoli tradotti (6)

1. **IT:** `Venice: DIEM a quota 6.000 e una settimana da 4,36 milioni già da record`  
   **EN:** `Venice: DIEM hits 6,000 wallets and a $4.36 million week that's already a record`  
   File: `content/posts/2026-12-13-venice-diem-6000-wallet-settimana-record-436-milioni.en.md`  
   URL EN: `/en/2026/12/venice-diem-6000-wallets-record-week-436-million/` — IT: `/2026/12/venice-diem-a-quota-6.000-e-una-settimana-da-436-milioni-già-da-record/`

2. **IT:** `Hermes v1.0.3: la patch che consolida tutto e fa parlare l'agente in un secondo`  
   **EN:** `Hermes v1.0.3: the patch that consolidates everything and makes the agent speak in a second`  
   File: `content/posts/2026-12-13-hermes-v103-patch-372-pr-e-voce-istantanea.en.md`  
   URL EN: `/en/2026/12/hermes-v103-patch-372-prs-instant-voice/` — IT: `/2026/12/hermes-v1.0.3-la-patch-che-consolida-tutto-e-fa-parlare-lagente-in-un-secondo/`

3. **IT:** `Bitcoin spezza il digiuno: 571 milioni negli ETF e la corsa post-quantum con SHRINCS`  
   **EN:** `Bitcoin breaks the fast: $571 million into ETFs and the post-quantum race with SHRINCS`  
   File: `content/posts/2026-12-13-bitcoin-etf-571-milioni-shrincs-post-quantum.en.md`  
   URL EN: `/en/2026/12/bitcoin-breaks-fast-571-million-etfs-shrincs-post-quantum/` — IT: `/2026/12/bitcoin-spezza-il-digiuno-571-milioni-negli-etf-e-la-corsa-post-quantum-con-shrincs/`

4. **IT:** `Venice corre verso il record: 4,36 milioni con due giorni di anticipo`  
   **EN:** `Venice sprinting toward a record: $4.36 million with two days to spare`  
   File: `content/posts/2026-12-12-venice-settimana-record-436-milioni.en.md`  
   URL EN: `/en/2026/12/venice-racing-to-record-436-million-two-days-early/` — IT: `/2026/12/venice-corre-verso-il-record-436-milioni-con-due-giorni-di-anticipo/`

5. **IT:** `Hermes v1.0.2 allinea il desktop: un solo numero per quattro canali`  
   **EN:** `Hermes v1.0.2 aligns the desktop: one number for four channels`  
   File: `content/posts/2026-12-12-hermes-v1-0-2-allinea-desktop.en.md`  
   URL EN: `/en/2026/12/hermes-v102-aligns-desktop-one-number-four-channels/` — IT: `/2026/12/hermes-v1.0.2-allinea-il-desktop-un-solo-numero-per-quattro-canali/`

6. **IT:** `Crypto tra euro digitale agile e Bitcoin sotto stress quantistico`  
   **EN:** `Crypto between an agile digital euro and a quantum-stressed Bitcoin`  
   File: `content/posts/2026-12-12-crypto-euro-digitale-quantum-ledger.en.md`  
   URL EN: `/en/2026/12/crypto-between-agile-digital-euro-and-quantum-stressed-bitcoin/` — IT: `/2026/12/crypto-tra-euro-digitale-agile-e-bitcoin-sotto-stress-quantistico/`

## Dettagli frontmatter

- `date` identica all'italiano, `draft: false`, `url: /en/...` in ASCII minuscolo con trattini.
- `categories` mappate: Venice.ai→Venice.ai, Crypto→Crypto, Hermes→Hermes, AI→AI, Blockchain→Blockchain.
- `tags` tradotti (nomi comuni) mantenendo nomi propri (Hermes Agent, VVV, DIEM, Bitcoin, SHRINCS, ecc.). BCE→ECB, euro digitale→digital euro.
- Corpo: nessuna riga con `#`, solo `##`, stessa struttura e tono dell'italiano, senza fatti aggiunti.
- Riga finale fonti: `*Verified sources: ...*` con testate/link/date identici.

## Link interni

`python3 scripts/lingua_link_inglesi.py --scrivi` eseguito: 0 link riscritti in 0 articoli (nessun link interno incrociato tra questi 6 che richiedesse rewrite). Coppie IT→EN con percorso dichiarato: 255.

## Commit e push

- `git add content/posts` + `git commit -m "feat(i18n): versione inglese di 6 articoli (2026-12-13)"` — commit `807f274`
- `git push` OK → `main` 11537b3..807f274

## Deploy

- Attesa `sleep 90` +Poll `gh run list deploy.yml`:
  - Run ID 49104290488 inizialmente `in_progress` (build + immagini condivisione + card v4)
  - Completato con `conclusion: success` dopo ~4 minuti.
- Se deploy non fosse stato success, stop senza rilancio — non necessario, deploy riuscito.

## Verifica dal vivo (UA browser Chrome/131)

Tutti con `curl -A "Mozilla/5.0 ... Chrome/131.0.0.0"` → 200:

- EN: tutti e 6 URL inglesi 200 (verificato)
- IT: tutti e 6 URL italiani (slug da titolo, permalink `/:year/:month/:title/`) 200 e contenenti titolo italiano

Nota Cloudflare: `curl -A "Mozilla/5.0"` generico dà 403 per Bot Fight; con UA Chrome completo 200 — comportamento atteso, documentato in MEMORY.md.

## Autocontrollo

- `ls content/posts/2026-12-13-*.en.md` elenca 4 file (3 di questa esecuzione + 1 preesistente `lallarme...` di commit 11537b3). La coda di 6 includeva anche 3 file del 2026-12-12, quindi il controllo `TODAY` stretto non copre l'intera coda — tutti e 6 i `.en.md` esistono e sono >200 parole (conteggi: 658, 638, 763, 515, 473, 830 parole con frontmatter).
- Nessun articolo con `draft: true` o <200 parole da saltare.
- Nessun overwrite di `.en.md` esistenti.

## Note / problemi

- Nessuna modifica fuori da `content/posts/*.en.md` e `reports/` — vincolo rispettato. File `.gitignore` e `scripts/xrep_*` modificati/cancellati non committati in questo giro (restano unstaged).
- Permalink IT verificato via `/it/sitemap.xml` e `/sitemap.xml` — slug da titolo, non da filename (istruzione rispettata).
