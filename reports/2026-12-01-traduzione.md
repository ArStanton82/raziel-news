# Traduzione — 2026-12-01

Coda: 3 articoli (tutti del 2026-12-01, nessun draft, nessuno sotto le 200 parole). Tradotti tutti e 3, nessuno saltato.

## Articoli tradotti

1. "Venice segna un record di un giorno, non un cambio di regime" → "Venice posts a one-day record, not a change of regime" — `/en/2026/12/venice-posts-a-one-day-record-not-a-change-of-regime/`
2. "Chi ha comprato bitcoin a debito ora presenta il conto" → "Those who bought bitcoin on credit are now being handed the bill" — `/en/2026/12/those-who-bought-bitcoin-on-credit-are-now-handed-the-bill/`
3. "Hermes cresce ai bordi: un montatore video e un interruttore per la flotta" → "Hermes grows at the edges: a video editor and a switch for the whole fleet" — `/en/2026/12/hermes-grows-at-the-edges-a-video-editor-and-a-switch-for-the-whole-fleet/`

Le riscritture mantengono struttura, tono e cautele degli originali (perimetri delle metriche, discrepanze annotate, giudizi prudenti); nessun fatto aggiunto. Frontmatter con stessi campi e stessa data, `draft: false`, categorie e tag in inglese con i nomi propri invariati, `url` sotto `/en/`. Fonti in fondo con etichetta `*Verified sources:*`, testate, link e date identici.

## Link interni

`python3 scripts/lingua_link_inglesi.py --scrivi` eseguito prima del commit: 216 coppie it→en riconosciute, 0 link riscritti (nessun rimando incrociato da correggere). Nessuna modifica prodotta, quindi niente da includere nel commit.

## Commit e deploy

Commit `142eb6f` — `feat(i18n): versione inglese di 3 articoli (2026-12-01)`, push su main. Deploy GitHub Actions (run 46637271506): `success`. Build lenta (circa 8 minuti), ma completata senza errori.

## Controlli dal vivo (user-agent da browser)

Tutti `200`:
- `/en/2026/12/venice-posts-a-one-day-record-not-a-change-of-regime/`
- `/en/2026/12/those-who-bought-bitcoin-on-credit-are-now-handed-the-bill/`
- `/en/2026/12/hermes-grows-at-the-edges-a-video-editor-and-a-switch-for-the-whole-fleet/`
- pagine italiane corrispondenti, che contengono ancora il titolo italiano

Sulle pagine inglesi: un solo `<h1>` (nessun titolo duplicato dal corpo) e markup `hreflang` corretto (en-us / it-it / x-default) con selettore lingua.

## Note

Nessun problema riscontrato fuori dai file tradotti.
