# Traduzione inglese — 2026-12-28

Coda iniziale: 3 articoli (tutti i `content/posts/*.md` del 2026-12-28 senza gemello `.en.md`). Tradotti tutti e 3, nessuno saltato (nessuno con `draft: true` o sotto le 200 parole).

## Articoli tradotti

| Titolo italiano | Titolo inglese | Percorso inglese |
|---|---|---|
| Il Natale più attaccato di sempre: tredici progetti in tre giorni e le banche asiatiche spente | The most hacked Christmas on record: thirteen projects in three days and Asian banks down | /en/2026/12/the-most-hacked-christmas-thirteen-projects-in-three-days/ |
| Hermes 1.1.2: 343 PR in una patch e la card che propone di ripetere il lavoro | Hermes 1.1.2: 343 PRs in one patch and the card that offers to repeat the job | /en/2026/12/hermes-1-1-2-343-prs-in-one-patch/ |
| Venice, lo staking torna positivo ma due wallet fanno il 98% | Venice staking turns positive again, but two wallets make 98% of it | /en/2026/12/venice-staking-turns-positive-but-two-wallets-make-98-percent/ |

File creati: `content/posts/2026-12-28-crypto-natale-hack-record.en.md`, `content/posts/2026-12-28-hermes-v112-343-pr-repeat-task.en.md`, `content/posts/2026-12-28-venice-w52-staking-due-wallet.en.md`.

## Link interni

`python3 scripts/lingua_link_inglesi.py --scriv` (con `--scriv` come da prompt): 0 link interni riscritti in 0 articoli. Nessuna modifica accessoria da includere nel commit.

## Commit e deploy

- Commit: `d916c34 feat(i18n): versione inglese di 3 articoli (2026-12-28)` — push su `main` riuscito (`d016164..d916c34`).
- Deploy GitHub Actions (`deploy.yml`, run 52285951556): conclusione `success` (circa 9 minuti, step lento «Immagini di condivisione per articolo»).

## Controlli dal vivo (UA browser)

| URL | HTTP |
|---|---|
| https://raziel.news/en/2026/12/the-most-hacked-christmas-thirteen-projects-in-three-days/ | 200 |
| https://raziel.news/en/2026/12/hermes-1-1-2-343-prs-in-one-patch/ | 200 |
| https://raziel.news/en/2026/12/venice-staking-turns-positive-but-two-wallets-make-98-percent/ | 200 |

Pagine italiane collegate (lette da `hreflang=it-it` delle pagine inglesi) — tutte 200 col titolo italiano intatto:

| URL italiano | HTTP | Titolo |
|---|---|---|
| /2026/12/il-natale-più-attaccato-di-sempre-tredici-progetti-in-tre-giorni-e-le-banche-asiatiche-spente/ | 200 | Il Natale più attaccato di sempre: tredici progetti in tre giorni e le banche asiatiche spente |
| /2026/12/hermes-1.1.2-343-pr-in-una-patch-e-la-card-che-propone-di-ripetere-il-lavoro/ | 200 | Hermes 1.1.2: 343 PR in una patch e la card che propone di ripetere il lavoro |
| /2026/12/venice-lo-staking-torna-positivo-ma-due-wallet-fanno-il-98/ | 200 | Venice, lo staking torna positivo ma due wallet fanno il 98% |

Le tre pagine inglesi emettono `hreflang` it-it / en-us / x-default corretti.

## Note

Nessun problema riscontrato. Il push via git su `main` questa volta è passato senza blocco di policy.
