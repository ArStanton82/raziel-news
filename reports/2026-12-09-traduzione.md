# Traduzione del 2026-12-09

Coda: 3 articoli (tutti i file `content/posts/*.md` senza gemello `.en.md`). Nessun file saltato: nessun `draft: true`, nessun articolo sotto le 200 parole.

## Articoli tradotti

1. "GameStop esce dal bitcoin: la cifra c'è, la perdita no" → "GameStop empties its bitcoin treasury: the number is in the filing, the loss is not" — `/en/2026/12/gamestop-empties-bitcoin-treasury/`
2. "Hermes Agent 1.0.0: la beta finisce e il rischio si sposta sui plugin" → "Hermes Agent 1.0.0: the beta ends and the risk moves to plugins" — `/en/2026/12/hermes-agent-1-0-risk-moves-to-plugins/`
3. "Il burn di Venice vive di crediti, non di abbonamenti" → "Venice's burn lives on credits, not on subscriptions" — `/en/2026/12/venice-burn-lives-on-credits/`

Commit: `f6ec575` — `feat(i18n): versione inglese di 3 articoli (2026-12-09)`, pushato su `main`.

`scripts/lingua_link_inglesi.py --scrivi`: 242 coppie note, 0 link interni da riscrivere (i tre articoli non hanno link interni verso pagine italiane), nessuna modifica aggiunta al commit.

## Deploy

`deploy.yml`, run `48292171918`: build e deploy `completed` / `success` (verificato con `gh run view`).

## Controlli dal vivo

User-agent da browser Chrome, tutti con risposta 200.

- `/en/2026/12/gamestop-empties-bitcoin-treasury/` → 200; pagina italiana `/2026/12/gamestop-esce-dal-bitcoin-la-cifra-c%C3%A8-la-perdita-no/` → 200, titolo italiano presente.
- `/en/2026/12/hermes-agent-1-0-risk-moves-to-plugins/` → 200; pagina italiana `/2026/12/hermes-agent-1.0.0-la-beta-finisce-e-il-rischio-si-sposta-sui-plugin/` → 200, titolo italiano presente.
- `/en/2026/12/venice-burn-lives-on-credits/` → 200; pagina italiana `/2026/12/il-burn-di-venice-vive-di-crediti-non-di-abbonamenti/` → 200, titolo italiano presente.

Il markup delle tre pagine inglesi emette gli `alternate hreflang` it-it / en-us / x-default corretti.

## Note

Niente fuori posto: nessun problema riscontrato in `scripts/`, `layouts/` o configurazione. Unica avvertenza operativa, invariata: con il solo `-A "Mozilla/5.0"` Cloudflare serve la pagina di challenge e non l'articolo; con lo user-agent Chrome completo le pagine rispondono regolarmente.
