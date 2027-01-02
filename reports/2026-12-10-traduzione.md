# Traduzione inglese — 2026-12-10

Coda: 3 articoli (tutti i `.md` di `content/posts/` privi di gemello `.en.md`). Nessun articolo saltato: nessun `draft: true`, nessuno sotto le 200 parole.

## Articoli tradotti

1. «Venice dimezza le emissioni, ma la supply non si restringe da sola» → "Venice halves emissions, but the supply does not shrink on its own" — `/en/2026/12/venice-halves-emissions/`
   - Italiano: `content/posts/2026-12-10-venice-emissioni-dimezzate.md`
   - Inglese: `content/posts/2026-12-10-venice-emissioni-dimezzate.en.md`
2. «Gemini 4 entra in Hermes, con tre clausole scritte in piccolo» → "Gemini 4 comes to Hermes, with three clauses in fine print" — `/en/2026/12/gemini-4-comes-to-hermes/`
   - Italiano: `content/posts/2026-12-10-hermes-gemini-ultra.md`
   - Inglese: `content/posts/2026-12-10-hermes-gemini-ultra.en.md`
3. «La Fed alza i tassi, il bitcoin si sgonfia in dieci minuti» → "The Fed hikes rates, and bitcoin deflates in ten minutes" — `/en/2026/12/the-fed-hikes-rates-bitcoin-deflates/`
   - Italiano: `content/posts/2026-12-10-fed-rialzo-bitcoin.md`
   - Inglese: `content/posts/2026-12-10-fed-rialzo-bitcoin.en.md`

Committato come `7f4a2a3`, messaggio `feat(i18n): versione inglese di 3 articoli (2026-12-10)`, push su `main` riuscito.

`scripts/lingua_link_inglesi.py --scrivi`: 245 coppie note, 0 link interni riscritti (nessun link interno negli articoli di oggi).

## Deploy

Run `deploy.yml` 48536166778: conclusione `success`.

## Controlli dal vivo (UA browser)

- `/en/2026/12/venice-halves-emissions/` → 200
- `/en/2026/12/gemini-4-comes-to-hermes/` → 200
- `/en/2026/12/the-fed-hikes-rates-bitcoin-deflates/` → 200
- Pagine italiane corrispondenti → 200, titolo italiano presente in tutte e tre
- hreflang presente sulla pagina inglese di prova (it-it / en-us / x-default) e selettore lingua attivo

## Note

- Autocontrollo `ls content/posts/2026-12-10-*.en.md`: tre file, uno per ogni articolo della coda, coda coperta.
- Nessun problema riscontrato fuori dai file di competenza.
