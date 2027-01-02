# Traduzione inglese — 2026-12-25

Coda: 3 articoli da tradurre (tutti del 2026-12-25), sotto il tetto di 6. Tradotti tutti e 3.

## Articoli tradotti

1. «Hayes dice «go long», VVV rientra a 32 dollari: un terzo dei burn a copertura»
   → "Hayes says “go long”, VVV back at $32: a third of the burns covers emission"
   → `/en/2026/12/hayes-says-go-long-vvv-back-at-32-a-third-of-the-burns-covers-emission/`
   → file `content/posts/2026-12-25-venice-hayes-copertura-burn.en.md`
2. «Hermes 1.1.1: il login rotto si ripara dal gateway, non dalle app»
   → "Hermes 1.1.1: the broken login is fixed from the gateway, not the apps"
   → `/en/2026/12/hermes-1-1-1-the-broken-login-is-fixed-from-the-gateway-not-the-apps/`
   → file `content/posts/2026-12-25-hermes-v111-login-mobile.en.md`
3. «Sberbank accende bitcoin nell'app di banca, ma prima c'è un test»
   → "Sberbank switches on bitcoin inside its banking app, but the test comes first"
   → `/en/2026/12/sberbank-switches-on-bitcoin-inside-its-banking-app-but-the-test-comes-first/`
   → file `content/posts/2026-12-25-crypto-sberbank-bitcoin-app.en.md`

Nessun articolo saltato: tutti `draft: false` e sopra le 200 parole.

## Link interni

`python3 scripts/lingua_link_inglesi.py --scrivi`: 295 coppie it→en con percorso dichiarato, link interni riscritti 0 in 0 articoli inglesi (nessuna modifica da includere).

## Commit e deploy

Commit `1c94e41` — `feat(i18n): versione inglese di 3 articoli (2026-12-25)` — pushato su main; `gh run list --workflow deploy.yml`: run su head `1c94e41` concluso `success` (il deploy ha richiesto circa 9 minuti di attesa dopo lo sleep di 90 s del primo controllo).

## Verifica dal vivo (curl -A "Mozilla/5.0 ... Chrome/131")

| URL | HTTP |
|---|---|
| /en/2026/12/hayes-says-go-long-vvv-back-at-32-a-third-of-the-burns-covers-emission/ | 200 |
| /en/2026/12/hermes-1-1-1-the-broken-login-is-fixed-from-the-gateway-not-the-apps/ | 200 |
| /en/2026/12/sberbank-switches-on-bitcoin-inside-its-banking-app-but-the-test-comes-first/ | 200 |
| /2026/12/hayes-dice-go-long-vvv-rientra-a-32-dollari-un-terzo-dei-burn-a-copertura/ | 200 |
| /2026/12/hermes-1.1.1-il-login-rotto-si-ripara-dal-gateway-non-dalle-app/ | 200 |
| /2026/12/sberbank-accende-bitcoin-nellapp-di-banca-ma-prima-c%C3%A8-un-test/ | 200 |

Titoli: le tre pagine italiane contengono ancora il titolo italiano; le tre inglesi mostrano il titolo inglese e il selettore lingua. Gli alternate hreflang (it-it / en-us / x-default) sono presenti e puntano alla coppia giusta.

## Note

Nessun problema fuori dai file di competenza. Coda residua: 0 articoli.
