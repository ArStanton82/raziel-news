# Traduzione inglese — 2026-12-16

Coda di oggi: 3 articoli (tutti senza gemello `.en.md`), tutti tradotti. Massimo 6 per esecuzione, coda esaurita.

## Articoli tradotti

1. «Venice toglie i rifiuti a Kimi K3.1 Pro: 92% in meno, ma non su ogni riga» → «Venice strips refusals from Kimi K3.1 Pro: 92% fewer, but not on every line»
   - file: `content/posts/2026-12-16-venice-obliteratus-kimi-k31.en.md`
   - percorso inglese: `/en/2026/12/venice-strips-refusals-kimi-k31-pro/`
2. «Kling 4.5 arriva in Hermes: il video diventa un'abilità dell'agente» → «Kling 4.5 lands in Hermes: video becomes an agent skill»
   - file: `content/posts/2026-12-16-hermes-kling-45-nous-portal.en.md`
   - percorso inglese: `/en/2026/12/kling-45-lands-in-hermes-video-becomes-an-agent-skill/`
3. «Londra mette un tetto alle stablecoin, Washington apre alle quote tokenizzate» → «London caps stablecoins, Washington opens the door to tokenized shares»
   - file: `content/posts/2026-12-16-crypto-boe-stablecoin-sec-quote-tokenizzate.en.md`
   - percorso inglese: `/en/2026/12/london-caps-stablecoins-washington-opens-to-tokenized-shares/`

Nessun articolo saltato (nessuno `draft: true`, tutti sopra le 200 parole).

## Pulizia dei link interni

`python3 scripts/lingua_link_inglesi.py --scrivi` eseguito prima del commit: 266 coppie italiano → inglese con percorso dichiarato, `_index.en.md` saltato (senza `url:`), **0 link riscritti** in 0 articoli inglesi. Nessuna modifica da includere.

## Commit e deploy

- commit `58f699c` — `feat(i18n): versione inglese di 3 articoli (2026-12-16)`, push su `main` riuscito.
- deploy.yml su `58f699c`: `success` (run avviata alle 11:31 UTC, chiusa dopo circa 6 minuti).

## Verifica dal vivo (user-agent da browser)

| URL | HTTP |
|---|---|
| `/en/2026/12/venice-strips-refusals-kimi-k31-pro/` | 200 |
| `/en/2026/12/kling-45-lands-in-hermes-video-becomes-an-agent-skill/` | 200 |
| `/en/2026/12/london-caps-stablecoins-washington-opens-to-tokenized-shares/` | 200 |

Pagine italiane corrispondenti: tutte 200 con il titolo italiano invariato:

- `Venice toglie i rifiuti a Kimi K3.1 Pro: 92% in meno, ma non su ogni riga`
- `Kling 4.5 arriva in Hermes: il video diventa un'abilità dell'agente`
- `Londra mette un tetto alle stablecoin, Washington apre alle quote tokenizzate`

Coppia bilingue verificata: `<link rel=alternate>` con `it-it`, `en-us` e `x-default` presenti sia sulle pagine italiane sia su quelle inglesi, con il selettore lingua `it` nella pagina inglese.

## Note

- La ricerca dello slug italiano è stata fatta dal sitemap `/it/sitemap.xml` (gli slug vengono dal titolo, non dal nome file).
- Nel repository restano file non tracciati di altri job (report di giorni passati, script di analisi, HTML di fetch): non sono stati toccati né committati, come da vincoli.
- Nessun problema riscontrato fuori dai file di traduzione.
