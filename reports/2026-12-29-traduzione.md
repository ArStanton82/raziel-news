# Traduzione inglese — 2026-12-29

Coda di partenza: 3 articoli (tutti pubblicati oggi in italiano, nessun altro arretrato in `content/posts/`). Tradotti tutti e 3, coda vuota a fine giro.

## Articoli tradotti

1. «VVV tocca i 38 dollari: il buy-and-burn costa il 58% in più» → «VVV hits $38: the buy-and-burn costs 58% more»
   - file: `content/posts/2026-12-29-venice-vvv-record-burn-caro.en.md`
   - percorso inglese: `/en/2026/12/vvv-hits-38-the-buy-and-burn-costs-58-percent-more/`
   - italiano: `/2026/12/vvv-tocca-i-38-dollari-il-buy-and-burn-costa-il-58-in-pi%C3%B9/`

2. «Dodici fix alla disinstallazione: il lavoro notturno di Hermes entra su main» → «Twelve uninstall fixes: Hermes's night work lands on main»
   - file: `content/posts/2026-12-29-hermes-uninstall-fifo.en.md`
   - percorso inglese: `/en/2026/12/twelve-uninstall-fixes-the-night-work-lands-on-main/`
   - italiano: `/2026/12/dodici-fix-alla-disinstallazione-il-lavoro-notturno-di-hermes-entra-su-main/`

3. «Mt. Gox si sveglia: 34.358 bitcoin verso otto indirizzi nuovi» → «Mt. Gox wakes up: 34,358 bitcoin to eight new addresses»
   - file: `content/posts/2026-12-29-crypto-mtgox-34358-btc.en.md`
   - percorso inglese: `/en/2026/12/mt-gox-wakes-up-34358-bitcoin-to-eight-new-addresses/`
   - italiano: `/2026/12/mt.-gox-si-sveglia-34.358-bitcoin-verso-otto-indirizzi-nuovi/`

Nessun articolo saltato: nessuno aveva `draft: true` e tutti superano ampiamente le 200 parole.

## Link interni

`python3 scripts/lingua_link_inglesi.py --scrivi`: 309 coppie con percorso dichiarato, `link interni riscritti: 0 in 0 articoli inglesi` (nessun link interno nei tre pezzi da correggere). Unico avviso: `_index.en.md` saltato perché privo di `url:` — comportamento atteso.

## Commit e deploy

- commit `b43d492` — `feat(i18n): versione inglese di 3 articoli (2026-12-29)`, soli tre file `.en.md` in `content/posts/`.
- push su `main` riuscito.
- deploy GitHub Actions (workflow `deploy.yml`, run su `b43d492`): job `build` ok in 9m38s, `conclusion: success` complessiva. La build è stata lenta (~15 minuti in tutto), verificata attendendo più giri.

## Verifica dal vivo (user-agent browser Mozilla/5.0)

| URL | HTTP | titolo |
|---|---|---|
| /en/2026/12/vvv-hits-38-the-buy-and-burn-costs-58-percent-more/ | 200 | VVV hits $38: the buy-and-burn costs 58% more |
| /en/2026/12/twelve-uninstall-fixes-the-night-work-lands-on-main/ | 200 | Twelve uninstall fixes: Hermes's night work lands on main |
| /en/2026/12/mt-gox-wakes-up-34358-bitcoin-to-eight-new-addresses/ | 200 | Mt. Gox wakes up: 34,358 bitcoin to eight new addresses |

Pagine italiane corrispondenti: tutte `200`, con i titoli italiani intatti («VVV tocca i 38 dollari…», «Dodici fix alla disinstallazione…», «Mt. Gox si sveglia: 34.358 bitcoin…»).

hreflang presenti sulle pagine inglesi: `it-it`, `en-us`, `x-default` puntano agli URL giusti.

## Note

- L'articolo 2 ha il titolo italiano con «entra su main»; in inglese reso «lands on main», slug con «the-night-work-lands-on-main».
- Il titolo italiano di Mt. Gox usa il punto come separatore delle migliaia (`34.358`), l'inglese la virgola: slug senza numeri ambigui.
- Nessun problema fuori dai file di mia competenza rilevato.
