# Traduzione inglese — 2026-11-29

Coda: 4 articoli (tutti del 2026-11-29), tutti tradotti. Nessun articolo saltato per `draft: true` o lunghezza insufficiente.

| Articolo italiano | Titolo inglese | Percorso inglese |
|---|---|---|
| WLFI, il prestito che si morde la coda | WLFI, the loan that bites its own tail | /en/2026/11/wlfi-the-loan-that-bites-its-own-tail/ |
| Il mese record dei burn VVV e la parte che il record non dice | VVV's record burn month, and the part the record leaves out | /en/2026/11/vvv-record-burn-month-and-what-it-leaves-out/ |
| Il paradiso che nessuno ha votato | The paradise nobody voted for | /en/2026/11/the-paradise-nobody-voted-for/ |
| Il desktop di Hermes impara ad aggiornarsi da solo | Hermes's desktop learns to update itself | /en/2026/11/hermes-desktop-learns-to-update-itself/ |

`scripts/lingua_link_inglesi.py --scrivi` eseguito prima del commit: 210 coppie it→en riconosciute, 0 link interni riscritti (`_index.en.md` saltato, non ha `url:`).

Commit `df169b2` (`feat(i18n): versione inglese di 4 articoli (2026-11-29)`), push su main riuscito.

Deploy: run `deploy.yml` su `df169b2` concluso **success**.

Controlli dal vivo (UA browser, curl):

- 4 pagine inglesi: tutte `200`; titoli inglesi corretti in `<title>`;
- 4 pagine italiane corrispondenti: tutte `200`, titolo italiano presente (slug italiano derivato dal titolo, conferma che i file italiani non sono stati toccati);
- su ogni pagina inglese `hreflang` it-it / en-us / x-default e selettore lingua IT: il cambio lingua funziona, contrariamente a quanto annotato in passato sull'assenza di hreflang nel markup;
- corpo inglese e riga `*Verified sources: ...*` renderizzati.

Nulla di rotto. Nessuna modifica fuori da `content/posts/*.en.md` e da questo report.
