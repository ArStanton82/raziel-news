# Traduzione — 2026-12-03

Coda: 3 articoli (tutti i `.md` del 2026-12-03 privi di gemello `.en.md`). Tradotti tutti e 3, sotto il tetto di 6.

## Articoli tradotti

1. «Novembre presenta il conto, e non tutto viene dal prezzo» → "November Sends the Bill, and Not All of It Comes From Price" — `/en/2026/12/november-sends-the-bill/`
2. «Il desktop di Hermes cambia pelle, ma solo sul canale main» → "Hermes Desktop Gets a New Shell, but Only on the Main Channel" — `/en/2026/12/hermes-desktop-gets-a-new-shell/`
3. «Venice ha bruciato un terzo dei suoi token, quasi tutto in una volta» → "Venice Burned a Third of Its Tokens, Almost All at Once" — `/en/2026/12/venice-burned-a-third-of-its-tokens/`

Nessun articolo saltato: tutti `draft: false` e sopra le 200 parole.

## Link interni

`scripts/lingua_link_inglesi.py --scrivi` eseguito prima del commit: 222 coppie it→en note, 0 link riscritti (nessun link interno nei tre pezzi). Nessuna modifica da includere.

## Commit e deploy

Commit `179c56d` — «feat(i18n): versione inglese di 3 articoli (2026-12-03)», push su main. Workflow deploy.yml (run 47096745363): **success** al primo tentativo, dopo circa 7 minuti di build.

## Verifica dal vivo (curl, UA browser)

- `/en/2026/12/november-sends-the-bill/` → **200**
- `/en/2026/12/hermes-desktop-gets-a-new-shell/` → **200**
- `/en/2026/12/venice-burned-a-third-of-its-tokens/` → **200**
- Pagine italiane corrispondenti → **200** tutte e tre, con il titolo italiano presente nell'HTML (2 occorrenze ciascuna).
- hreflang presente e corretto sulle pagine inglesi: `it-it`, `en-us`, `x-default` verso l'URL italiano; selettore lingua IT presente.

## Altro

Nessun problema fuori dai file `.en.md`. Restano fuori dal commit, come sempre, i file non tracciati di altri job (`reports/`, `scripts/`, `cache/`, `x-2026-12-01/`, `static/images/card-bg/`, `ct-fetch*.sh`, `verify-x.py`): non toccati.
