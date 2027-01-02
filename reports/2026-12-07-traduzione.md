# Traduzione inglese — 2026-12-07

Coda: 3 articoli (tutti i file `content/posts/*.md` senza gemello `.en.md`). Tutti tradotti, nessuno saltato.

## Articoli tradotti

1. «La crittografia diventa una questione di Stato» → «Cryptography becomes a matter of state» — /en/2026/12/cryptography-becomes-a-matter-of-state/
2. «Hermes, il desktop si rifà intorno alle conversazioni e l'app si avvicina al telefono» → «Hermes rebuilds the desktop around conversations as the app edges toward the phone» — /en/2026/12/hermes-desktop-rebuilds-around-conversations/
3. «Venice: la domanda tocca i record mentre il token scende» → «Venice: demand hits records while the token slides» — /en/2026/12/venice-demand-hits-records-while-the-token-slides/

Commit: f5c300c — `feat(i18n): versione inglese di 3 articoli (2026-12-07)`, push su main riuscito.

`scripts/lingua_link_inglesi.py --scrivi`: eseguito, 0 link interni riscritti (236 coppie note, nessuna corrispondenza da correggere in questi tre file).

## Deploy

`deploy.yml` sul commit f5c300c: conclusione `success` (run completato, verificato con `gh run list`).

## Controlli dal vivo (UA browser, dopo il deploy)

- Pagine inglesi: 200 / 200 / 200. Titolo inglese presente in pagina (verificato su un articolo).
- Pagine italiane corrispondenti: 200 / 200 / 200, con il titolo italiano intatto.
- Markup hreflang presente e corretto (it-it / en-us / x-default) sulla pagina inglese verificata.

## Note

- Nessun problema riscontrato fuori dai file di competenza.
- La coda per i prossimi giri è vuota: non restano articoli italiani senza gemello inglese.
