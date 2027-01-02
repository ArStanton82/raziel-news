# Traduzione inglese — 2026-12-05

Coda di partenza: 4 articoli senza gemello `.en.md`, tutti del 2026-12-05. Nessuno con `draft: true`, nessuno sotto le 200 parole. Tradotti tutti e 4 (sotto il tetto di 6).

## Articoli tradotti

1. «Bitcoin sotto i 45 mila: anatomia di un crollo che non è un attacco» → *Bitcoin below $45K: anatomy of a crash that is not an attack* — `/en/2026/12/bitcoin-below-45k-anatomy-of-a-crash-that-is-not-an-attack/`
2. «Omarchy 4.6 mette il modello dentro la macchina e Chrome dentro il sistema» → *Omarchy 4.6 puts the model inside the machine and Chrome inside the system* — `/en/2026/12/omarchy-4-6-puts-the-model-inside-the-machine-and-chrome-inside-the-system/`
3. «Il catalogo è il prodotto: Hermes mette in vetrina un plugin che pianifica la settimana» → *The catalog is the product: Hermes puts a week-planning plugin in the shop window* — `/en/2026/12/the-catalog-is-the-product-hermes-puts-a-week-planning-plugin-in-the-shop-window/`
4. «VVV regge il crollo, ma è un rimbalzo su un mercato sempre più sottile» → *VVV holds through the crash, but it is a bounce in an ever-thinner market* — `/en/2026/12/vvv-holds-through-the-crash-but-it-is-a-bounce-in-an-ever-thinner-market/`

Categorie inglesi usate: Crypto, Blockchain, Omarchy, AI, Hermes, Venice.ai. Tag tradotti con i nomi propri lasciati intatti. Data identica all'italiano.

## Link interni

`python3 scripts/lingua_link_inglesi.py --scrivi`: 0 link riscritti (le coppie vivevano già tutte sulla stessa data, nessun link incrociato da correggere). Nessuna modifica extra da includere nel commit.

## Commit e deploy

Commit `439d044` — `feat(i18n): versione inglese di 4 articoli (2026-12-05)`, push su `main` riuscito. Deploy Actions run `47514928546`: `conclusion: success`. Il passo «Immagini di condivisione per articolo» ha tenuto la corsa in coda per circa 7 minuti, senza errori.

## Verifica dal vivo (user-agent browser)

- Tutte e 4 le pagine inglesi: **200**.
- Tutte e 4 le pagine italiane corrispondenti: **200**, con il titolo italiano ancora in pagina (verificato leggendo il `<title>`).
- Su una pagina inglese campione: `<title>` in inglese e hreflang presenti.

## Problemi

Nessuno. Nota letta ma non corretta (fuori dai miei file): l'articolo italiano su Omarchy porta un campo `url:` con il percorso italiano, mentre gli altri articoli italiani non lo hanno — non crea effetti, il percorso inglese è comunque dichiarato nel file `.en.md` ed è quello che il test ha verificato.
