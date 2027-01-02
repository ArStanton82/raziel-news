# Traduzione inglese — 2026-12-18

Coda del giorno: 3 articoli (tutti i `*.md` di `content/posts/` privi di gemello `.en.md`), tutti tradotti. Dopo il giro la coda è vuota.

## Articoli tradotti

| Titolo italiano | Titolo inglese | Percorso inglese |
|---|---|---|
| Venice, il catalogo corre sul video: Magi-2 e Muse Video 2 | Venice's catalog goes video: Magi-2 and Muse Video 2 | `/en/2026/12/venice-catalog-goes-video-magi-2-and-muse-video-2/` |
| Sedici lingue per Hermes Agent e la 1.0.7 arrivata stanotte | Sixteen languages for Hermes Agent, and 1.0.7 that landed overnight | `/en/2026/12/sixteen-languages-hermes-agent-and-1-0-7-landed-overnight/` |
| Block paga 964 milioni al DOJ: il conto delle falle AML di Cash App | Block pays $964 million to the DOJ: the bill for Cash App's AML failures | `/en/2026/12/block-pays-964-million-doj-cash-app-aml-failures/` |

Nessun articolo saltato: tutti con `draft: false` e oltre 200 parole.

## Link interni

`python3 scripts/lingua_link_inglesi.py --scrivi` — 272 coppie italiano → inglese con percorso dichiarato, 0 link interni riscritti in 0 articoli inglesi (nessuna modifica da includere).

## Commit e deploy

- Commit `c39e417`: `feat(i18n): versione inglese di 3 articoli (2026-12-18)` (3 file, 84 inserzioni), pushato su `main`.
- Workflow `deploy.yml` (run 50286399095): conclusione `success`. La build ha impiegato circa 7 minuti, in gran parte nel passo «Card di condivisione = scheda del sito (v4)».

## Controlli dal vivo (curl con UA da browser, dopo il deploy)

| URL | HTTP |
|---|---|
| `/en/2026/12/venice-catalog-goes-video-magi-2-and-muse-video-2/` | 200 |
| `/en/2026/12/sixteen-languages-hermes-agent-and-1-0-7-landed-overnight/` | 200 |
| `/en/2026/12/block-pays-964-million-doj-cash-app-aml-failures/` | 200 |
| `/2026/12/venice-il-catalogo-corre-sul-video-magi-2-e-muse-video-2/` | 200 |
| `/2026/12/sedici-lingue-per-hermes-agent-e-la-1.0.7-arrivata-stanotte/` | 200 |
| `/2026/12/block-paga-964-milioni-al-doj-il-conto-delle-falle-aml-di-cash-app/` | 200 |

- Titoli italiani presenti nelle pagine italiane: sì (tutti e tre).
- Titoli inglesi presenti nelle pagine inglesi: sì (tutti e tre).
- `hreflang` it-it / en-us / x-default e selettore lingua IT sulle tre pagine inglesi: presenti.
- I tre URL inglesi compaiono nel sitemap `/en/sitemap.xml`.

## Note

- L'articolo «2026-12-18-venice-video-magi2-muse2» ha titolo italiano con «Magi-2 e Muse Video 2»; reso inglese con «and» nello slug. Nessun problema rilevato.
- Gli eventuali file non tracciati in radice (a.htm, certik.html, cache/, ct-fetch*.sh, ecc.) non sono stato toccati: fuori dai file di mia competenza.
