# Traduzione inglese — 2026-12-30

Coda di partenza: 3 articoli (tutti pubblicati oggi in italiano, nessun arretrato). Tradotti tutti e 3, coda vuota a fine giro.

## Articoli tradotti

1. «Coinbase ammette 87,5 milioni: l'errore era un cambio di proprietario» → «Coinbase admits $87.5 million: the error was a change of owner»
   - file: `content/posts/2026-12-30-crypto-coinbase-87milioni-kalshi.en.md`
   - percorso inglese: `/en/2026/12/coinbase-admits-87-5-million-the-error-was-a-change-of-owner/`
   - italiano: `/2026/12/coinbase-ammette-875-milioni-lerrore-era-un-cambio-di-proprietario/`

2. «Cinque falle in trentasei minuti: la notte degli advisory di Hermes» → «Five holes in thirty-six minutes: the night of the Hermes advisories»
   - file: `content/posts/2026-12-30-hermes-advisory-dashboard.en.md`
   - percorso inglese: `/en/2026/12/five-holes-in-thirty-six-minutes-the-night-of-the-hermes-advisories/`
   - italiano: `/2026/12/cinque-falle-in-trentasei-minuti-la-notte-degli-advisory-di-hermes/`

3. «Il record di VVV è durato poche ore, la sostanza sta negli abbonamenti» → «The VVV record lasted a few hours: the substance is in the subscriptions»
   - file: `content/posts/2026-12-30-venice-vvv-record-abbonamenti.en.md`
   - percorso inglese: `/en/2026/12/the-vvv-record-lasted-a-few-hours-the-substance-is-in-the-subscriptions/`
   - italiano: `/2026/12/il-record-di-vvv-%C3%A8-durato-poche-ore-la-sostanza-sta-negli-abbonamenti/`

Nessun articolo saltato: nessuno aveva `draft: true` e tutti superano le 200 parole (687, 636 e 701 parole i file inglesi).

## Link interni

`python3 scripts/lingua_link_inglesi.py --scrivi`: 312 coppie con percorso dichiarato, `link interni riscritti: 0 in 0 articoli inglesi`. Unico avviso: `_index.en.md` saltato perché privo di `url:` — comportamento atteso.

## Commit e deploy

- commit `54e41c5` — `feat(i18n): versione inglese di 3 articoli (2026-12-30)`, soli tre file `.en.md` in `content/posts/`.
- push su `main` riuscito (`96802d0..54e41c5`).
- deploy GitHub Actions (workflow `deploy.yml`, run 52740926747 su `54e41c5`): job `build` ok (11:31:07Z→11:40:39Z), job `deploy` ok, `conclusion: success` complessiva in 10m10s.

## Verifica dal vivo (user-agent browser Mozilla/5.0)

| URL | HTTP | titolo |
|---|---|---|
| /en/2026/12/coinbase-admits-87-5-million-the-error-was-a-change-of-owner/ | 200 | Coinbase admits $87.5 million: the error was a change of owner |
| /en/2026/12/five-holes-in-thirty-six-minutes-the-night-of-the-hermes-advisories/ | 200 | Five holes in thirty-six minutes: the night of the Hermes advisories |
| /en/2026/12/the-vvv-record-lasted-a-few-hours-the-substance-is-in-the-subscriptions/ | 200 | The VVV record lasted a few hours: the substance is in the subscriptions |

Pagine italiane corrispondenti: tutte `200`, con i titoli italiani intatti («Coinbase ammette 87,5 milioni…», «Cinque falle in trentasei minuti…», «Il record di VVV è durato poche ore…»).

hreflang presenti sulle pagine inglesi: `it-it`, `en-us`, `x-default` puntano agli URL giusti; le pagine italiane hanno il `<link rel=alternate hreflang=en-us>` verso il gemello inglese.

## Note

- Tag tradotti dove sono nomi comuni: `sicurezza`→`security`, `abbonamenti`→`subscriptions`; nomi propri e ticker lasciati come sono (hermes, venice, vvv, coinbase, solana, cftc, kalshi, etf).
- La riga delle fonti resta in fondo dopo `---` con l'etichetta `*Verified sources:*`; testate, link, numeri e note sulle discrepanze sono identici all'italiano.
- Nessun problema fuori dai file di mia competenza rilevato.
