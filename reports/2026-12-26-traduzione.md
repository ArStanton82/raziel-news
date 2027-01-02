# Traduzione inglese — 2026-12-26

Coda: 4 articoli (nessun altro `*.md` senza gemello `.en.md`). Tradotti tutti e 4.

| Titolo italiano | Titolo inglese | Percorso inglese |
|---|---|---|
| Dentro Venice, dove il token non possiede l'azienda | Inside Venice: the token does not own the company | /en/2026/12/inside-venice-the-token-does-not-own-the-company/ |
| Omarchy manda lo shim in revisione: chi firma l'avvio | Omarchy sends its shim for review: who signs the boot | /en/2026/12/omarchy-sends-its-shim-for-review-who-signs-the-boot/ |
| Hermes, il comando che Matrix non mostra per intero | Hermes, the command Matrix does not show in full | /en/2026/12/hermes-the-command-matrix-does-not-show-in-full/ |
| Natale a 50mila: bitcoin, ETF e due incidenti | Christmas at 50k: bitcoin, ETFs and two incidents | /en/2026/12/christmas-at-50k-bitcoin-etfs-and-two-incidents/ |

File creati: `content/posts/2026-12-26-venice-dentro-la-societa-privata.en.md`, `2026-12-26-omarchy-shim-revisione-chi-firma-avvio.en.md`, `2026-12-26-hermes-matrix-comando-nascosto.en.md`, `2026-12-26-bitcoin-natale-etf-coinbase-lido.en.md`.

Nessun articolo saltato: tutti `draft: false` e sopra le 200 parole.

`scripts/lingua_link_inglesi.py --scrivi`: 299 coppie italiano → inglese con percorso dichiarato, 0 link interni riscritti (nessun articolo inglese puntava a una pagina italiana di cui esistesse il gemello).

Commit: `feat(i18n): versione inglese di 4 articoli (2026-12-26)` — solo i 4 `.en.md` in `content/posts`, push su main riuscito (`1d026d4..8312b67`).

Deploy: run `deploy.yml` su commit `8312b674` concluso `success` (il passo «Card di condivisione = scheda del sito (v4)» ha impiegato circa un quarto d'ora, poi build e Pages).

Controlli dal vivo (user-agent Chrome, 26/12/2026):

| URL inglese | HTTP | URL italiano (hreflang it-it) | HTTP | Titolo italiano in pagina |
|---|---|---|---|---|
| /en/2026/12/inside-venice-the-token-does-not-own-the-company/ | 200 | /2026/12/dentro-venice-dove-il-token-non-possiede-lazienda/ | 200 | sì |
| /en/2026/12/omarchy-sends-its-shim-for-review-who-signs-the-boot/ | 200 | /2026/12/omarchy-shim-revisione-chi-firma-avvio/ | 200 | sì |
| /en/2026/12/hermes-the-command-matrix-does-not-show-in-full/ | 200 | /2026/12/hermes-il-comando-che-matrix-non-mostra-per-intero/ | 200 | sì |
| /en/2026/12/christmas-at-50k-bitcoin-etfs-and-two-incidents/ | 200 | /2026/12/natale-a-50mila-bitcoin-etf-e-due-incidenti/ | 200 | sì |

Le quattro pagine inglesi escono con `<title>` inglese, `canonical` su `/en/...`, alternati hreflang it-it / en-us / x-default e descrizione inglese; il selettore lingua IT punta alla pagina italiana corrispondente. Le pagine italiane danno 200 col titolo italiano al loro posto.

Nessun problema trovato fuori dai file di mia competenza. Note: la coda è stata coperta per intero, resta 0 articoli in attesa.
