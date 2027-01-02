# Traduzione inglese — 2026-12-08

Coda: 3 articoli (tutti quelli senza gemello `.en.md` nel repository), tutti tradotti in questo giro.
Massimo di 6 per esecuzione non raggiunto: la coda si è esaurita con questi 3.

## Articoli tradotti

1. «Il settimo record di burn non rende VVV deflazionistico» → «The seventh record burn does not make VVV deflationary»
   - file: `content/posts/2026-12-08-venice-burn-record-copertura.en.md`
   - percorso inglese: `/en/2026/12/seventh-record-burn-not-deflationary/`

2. «Hermes affitta il modello e si tiene il ciclo» → «Hermes rents the model and keeps the loop»
   - file: `content/posts/2026-12-08-hermes-abbonamenti-modelli.en.md`
   - percorso inglese: `/en/2026/12/hermes-rents-the-model-keeps-the-loop/`

3. «Bitcoin ha scoperto che la crittografia ha una data di scadenza» → «Bitcoin has discovered that cryptography comes with an expiry date»
   - file: `content/posts/2026-12-08-bitcoin-crittografia-scadenza.en.md`
   - percorso inglese: `/en/2026/12/bitcoin-cryptography-expiry-date/`

Nessun articolo saltato: tutti e tre hanno `draft: false` e oltre 200 parole.

## Pulizia automatica

`python3 scripts/lingua_link_inglesi.py --scrivi` eseguito prima del commit: 239 coppie note, 0 link riscritti, nessuna modifica da includere. Le tre versioni inglesi non hanno `url:` mancanti (`_index.en.md` saltato come sempre, è l'indice).

## Commit e deploy

- commit `3acdbff` — `feat(i18n): versione inglese di 3 articoli (2026-12-08)` — pushato su `main`.
- run `deploy.yml` 48050547074: il passo «Immagini di condivisione per articolo» è rimasto in corso per circa dieci minuti, poi la catena è proseguita. Conclusione finale: `success`.

## Controlli dal vivo (user-agent browser)

Pagine inglesi, tutte `200`:

- `/en/2026/12/seventh-record-burn-not-deflationary/` → 200
- `/en/2026/12/hermes-rents-the-model-keeps-the-loop/` → 200
- `/en/2026/12/bitcoin-cryptography-expiry-date/` → 200

Pagine italiane corrispondenti (URL letti da `https://raziel.news/it/sitemap.xml`), tutte `200` e con il titolo italiano ancora presente nel corpo:

- `/2026/12/il-settimo-record-di-burn-non-rende-vvv-deflazionistico/` → 200, titolo presente
- `/2026/12/hermes-affitta-il-modello-e-si-tiene-il-ciclo/` → 200, titolo presente
- `/2026/12/bitcoin-ha-scoperto-che-la-crittografia-ha-una-data-di-scadenza/` → 200, titolo presente

Markup delle pagine inglesi: un solo `<h1>`, tag `hreflang` presenti, selettore lingua verso la versione italiana presente su tutte e tre.

## Problemi fuori dal perimetro

Nessuno rilevato.
