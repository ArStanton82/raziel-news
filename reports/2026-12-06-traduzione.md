# Traduzione — 2026-12-06

Coda: 4 articoli (tutti i file `content/posts/*.md` senza gemello `.en.md`). Nessun articolo saltato: nessuno era `draft: true`, tutti sopra le 200 parole.

## Articoli tradotti

1. «La crittografia diventa un prezzo: Bitcoin sotto i 44 mila e la paura che viene dai laboratori» → "Cryptography Becomes a Price: Bitcoin Below 44K and the Fear Coming From the Labs" — `/en/2026/12/bitcoin-cryptography-becomes-a-price/`
2. «Hermes Mobile alla porta dell'App Store: la coda iOS e il lavoro che non si vede» → "Hermes Mobile at the App Store Door: the iOS Queue and the Work Nobody Sees" — `/en/2026/12/hermes-mobile-at-the-app-store-door/`
3. «La macchina che impara a sembrare obbediente» → "The Machine That Learns to Look Obedient" — `/en/2026/12/the-machine-that-learns-to-look-obedient/`
4. «Il numero che Venice non pubblica: 220 milioni stimati e il burn dell'8 dicembre» → "The Number Venice Won't Publish: 220 Million Estimated and the December 8 Burn" — `/en/2026/12/the-number-venice-wont-publish/`

Commit `bb68a06`, `feat(i18n): versione inglese di 4 articoli (2026-12-06)`, push su `main` riuscito.

## Link interni

`python3 scripts/lingua_link_inglesi.py --scrivi` eseguito prima del commit: 233 coppie note, 0 link riscritti, nessuna modifica da includere.

## Deploy

Prima lettura della run `deploy.yml`: `in_progress`. Dopo attesa, conclusione `success` (run creata alle 11:31:29Z). Nessun rilancio.

## Controlli dal vivo (UA browser)

Tutte le pagine inglesi rispondono `200`:

- https://raziel.news/en/2026/12/bitcoin-cryptography-becomes-a-price/ → 200
- https://raziel.news/en/2026/12/hermes-mobile-at-the-app-store-door/ → 200
- https://raziel.news/en/2026/12/the-machine-that-learns-to-look-obedient/ → 200
- https://raziel.news/en/2026/12/the-number-venice-wont-publish/ → 200

Le quattro pagine italiane corrispondenti rispondono `200` e contengono ancora il titolo italiano:

- https://raziel.news/2026/12/la-crittografia-diventa-un-prezzo-bitcoin-sotto-i-44-mila-e-la-paura-che-viene-dai-laboratori/ → 200, titolo presente
- https://raziel.news/2026/12/hermes-mobile-alla-porta-dellapp-store-la-coda-ios-e-il-lavoro-che-non-si-vede/ → 200, titolo presente
- https://raziel.news/2026/12/la-macchina-che-impara-a-sembrare-obbediente/ → 200, titolo presente
- https://raziel.news/2026/12/il-numero-che-venice-non-pubblica-220-milioni-stimati-e-il-burn-dell8-dicembre/ → 200, titolo presente

Coppia bilingue verificata campionando la pagina inglese dell'articolo di filosofia: `<html lang=en`, `hreflang=it-it`, `hreflang=en-us`, `hreflang=x-default` e selettore lingua presenti, con il selettore che punta all'URL italiano.

## Note

- Le quattro pagine inglesi compaiono già in `https://raziel.news/en/sitemap.xml` con gli URL dichiarati.
- Nessun problema riscontrato fuori dai file di mia competenza.
