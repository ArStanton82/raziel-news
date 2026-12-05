# Traduzione — 2026-12-02

Coda: 3 articoli (tutti del 2 dicembre, nessun arretrato). Tutti tradotti, nessuno saltato.

## Articoli tradotti

1. «Hermes 0.23.6: 586 PR in una patch e i canali di messaggistica escono dal core» → «Hermes 0.23.6: 586 PRs in one patch, and messaging channels leave the core» — `/en/2026/12/hermes-0-23-6-586-prs-in-one-patch-channels-out-of-the-core/`
2. «A vent'anni non si scommette: la lezione di New York a Kalshi» → «Not at twenty: New York's lesson to Kalshi» — `/en/2026/12/not-at-twenty-new-yorks-lesson-to-kalshi/`
3. «Venice entra nel catalogo plugin di Hermes: prima la distribuzione, poi il conto» → «Venice joins the Hermes plugin catalog: distribution first, the bill later» — `/en/2026/12/venice-joins-hermes-plugin-catalog-distribution-first-the-bill-later/`

File creati: i tre `content/posts/2026-12-02-*.en.md` corrispondenti. Categorie: `Hermes, AI`, `Crypto, Blockchain`, `Venice.ai, AI`. Tag tradotti nei nomi comuni, nomi propri invariati. Fonti in fondo, etichetta `*Verified sources: ...*`, testate e date identiche.

`scripts/lingua_link_inglesi.py --scriwi` eseguito prima del commit: 0 link interni riscritti, nessuna modifica aggiuntiva.

## Deploy

Commit `1d5618f`, push su main. Run GitHub Actions `deploy.yml` (id 46872045141): conclusione **success** alle 11:39 UTC, dopo circa 7 minuti e mezzo di esecuzione. Nessun rilancio.

## Verifica dal vivo (UA browser)

- Le tre pagine inglesi: `200`, titolo inglese corretto nell'`<title>`, hreflang it-it / en-us / x-default presenti su tutte e tre.
- Le tre pagine italiane corrispondenti: `200`, titolo italiano ancora presente nel corpo.
- Selettore IT/EN presente sulle pagine inglesi.

## Note

- Le pagine sono minificate e gli attributi HTML escono senza virgolette (`hreflang=it-it`): un primo controllo con grep quotato dava falsi negativi, rifatto senza virgolette e tutto presente.
- Nessun problema fuori dai file `.en.md`. Nulla da segnalare su tema, layout o script.
