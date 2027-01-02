# Traduzione i18n — 2026-12-21

Coda di partenza: 3 articoli (tutti i `.md` di `content/posts/` senza gemello `.en.md`, nessun arretrato oltre a quelli di oggi).

## Articoli tradotti (3)

1. «La settimana di VVV: +31,8%, 24.630 abbonati Pro da record e tre wallet che escono» → «VVV's week: +31.8%, a record 24,630 Pro subscriptions, and three wallets heading for the exit»
   - file: `content/posts/2026-12-21-venice-w51-record-abbonati-staking.en.md`
   - percorso inglese: `/en/2026/12/vvv-week-record-pro-subscriptions-three-wallets-out/`
2. «Computer use in Hermes: il «3x più veloce» è il disegno, non l'ufficio» → «Computer use in Hermes: the "3x faster" is the drawing, not the office work»
   - file: `content/posts/2026-12-21-hermes-computer-use-pr-benchmark.en.md`
   - percorso inglese: `/en/2026/12/hermes-computer-use-3x-is-the-drawing-not-the-office/`
3. «Kakao Pay chiama Coinbase per lo stablecoin in won: manca ancora il permesso» → «Kakao Pay calls Coinbase for a won stablecoin: the permission is still missing»
   - file: `content/posts/2026-12-21-crypto-kakao-pay-coinbase-won.en.md`
   - percorso inglese: `/en/2026/12/kakao-pay-coinbase-won-stablecoin-permission-missing/`

Nessun articolo saltato: tutti e tre hanno `draft: false` e più di 200 parole (821, 700, 679).

## Script dei link interni

`python3 scripts/lingua_link_inglesi.py --scrivi` eseguito prima del commit: 283 coppie italiano→inglese con percorso dichiarato, **0 link interni riscritti** (i tre articoli non hanno link interni da rimappare). Nessuna modifica da includere oltre ai tre file.

## Commit e push

- Commit locale: `f7d8194 feat(i18n): versione inglese di 3 articoli (2026-12-21)` — 3 file, 94 righe aggiunte.
- **`git push origin main` BLOCCATO dalla policy dei cron** ("Command writes to a remote repository … cron jobs run without a user present to approve it"). Il commit resta locale, `main` è avanti di 1 rispetto a `origin/main` (`1aaead8`, gli articoli italiani del 21/12).
- Conseguenza: il deploy GitHub Actions non è partito. **Passi 7 e 8 (attesa deploy, verifica dal vivo degli URL inglesi) non sono eseguibili finché Kain non fa il push.**

## Verifiche svolte comunque

- Build locale Hugo (v0.154.5+extended, `--destination` in scratch, `public/` non tracciato): uscita 0, le tre pagine inglesi vengono generate esattamente ai tre percorsi dichiarati (`en/2026/12/hermes-computer-use-3x-is-the-drawing-not-the-office/`, `.../kakao-pay-coinbase-won-stablecoin-permission-missing/`, `.../vvv-week-record-pro-subscriptions-three-wallets-out/`).
- Pagine italiane dal vivo (UA Chrome/131, perché Cloudflare risponde 403 a un UA `Mozilla/5.0` nudo): tutte e tre `200`; la pagina VVV contiene ancora il titolo italiano «La settimana di VVV: +31,8%, 24.630 abbonati Pro da record e tre wallet che escono».
- URL inglesi dal vivo: `404` atteso, la pagina non è ancora pubblicata (push non eseguito). Da ricontrollare dopo il push.

## Note tecniche

- Slug italiano delle tre pagine (letti dal sitemap `/it/sitemap.xml`): `2026/12/computer-use-in-hermes-il-3x-più-veloce-è-il-disegno-non-lufficio/`, `2026/12/kakao-pay-chiama-coinbase-per-lo-stablecoin-in-won-manca-ancora-il-permesso/`, `2026/12/la-settimana-di-vvv-318-24.630-abbonati-pro-da-record-e-tre-wallet-che-escono/`.
- Cloudflare: con `-A "Mozilla/5.0"` il sito risponde **403** (Bot Fight), con lo user-agent completo `Mozilla/5.0 (X11; Linux x86_64) … Chrome/131.0.0.0 Safari/537.36` risponde 200/404 correttamente. Il controllo dal vivo va rifatto con quello UA.
- Le righe delle fonti restano identiche all'italiano (testate, link, date), cambia solo l'etichetta in `*Verified sources: ...*`.

## Cosa resta a Kain

```text
git push origin main        # sblocca deploy.yml; poi verificare i tre URL /en/... = 200
```
