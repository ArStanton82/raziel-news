# Traduzione inglese — 2027-01-01

Coda di partenza: 3 articoli (`2027-01-01-venice-ricavi-300-milioni.md`, `2027-01-01-hermes-chat-brevi-lezioni.md`, `2027-01-01-crypto-bitcoin-anno-rosso-etf.md`). Tutti tradotti, nessuno saltato (nessun `draft: true`, tutti sopra le 200 parole). Nessun altro articolo in coda: i file fino al 31/12/2026 hanno già il gemello `.en.md`.

## Articoli tradotti (3)

1. «Venice dice di aver superato i 300 milioni annualizzati: ritmo sì, incasso è un'altra cosa» → "Venice says it passed $300 million annualized: the pace is there, the cash is another matter"
   - file: `content/posts/2027-01-01-venice-ricavi-300-milioni.en.md`
   - percorso inglese: `/en/2027/01/venice-says-it-passed-300-million-annualized-the-pace-is-there-the-cash-is-another-matter/`
   - categories `["Venice.ai", "AI"]`, tags: revenue/richiamo ai nomi propri invariati.

2. «Hermes impara dalle chat brevi: la correzione di due righe non si perde più» → "Hermes learns from short chats: the two-line correction no longer gets lost"
   - file: `content/posts/2027-01-01-hermes-chat-brevi-lezioni.en.md`
   - percorso inglese: `/en/2027/01/hermes-learns-from-short-chats-the-two-line-correction-no-longer-gets-lost/`
   - categories `["Hermes", "AI"]`.

3. «Bitcoin chiude il 2026 a −43,6%: primo doppio anno rosso, e gli ETF cambiano segno» → "Bitcoin ends 2026 down 43.6%: first back-to-back losing year, and ETFs change sign"
   - file: `content/posts/2027-01-01-crypto-bitcoin-anno-rosso-etf.en.md`
   - percorso inglese: `/en/2027/01/bitcoin-ends-2026-down-43-6-first-back-to-back-losing-year-and-etfs-change-sign/`
   - categories `["Crypto", "Blockchain"]` (l'italiano ha `["Crypto", "Bitcoin"]`: «Bitcoin» non è una categoria della tassonomia inglese usata dal sito, tutte le altre 89 versioni inglesi di articoli Bitcoin stanno su Crypto+Blockchain).

## Script dei link

`python3 scripts/lingua_link_inglesi.py --scrivi`: 318 coppie italiano→inglese con percorso dichiarato, 0 link interni riscritti in 0 articoli inglesi (nessuna modifica da includere nel commit).

## Commit e deploy

- commit `f32bc53` — `feat(i18n): versione inglese di 3 articoli (2027-01-01)`, 3 file, push su `main` riuscito.
- deploy GitHub Actions (workflow `deploy.yml`, run 53132307732, head `f32bc53`): conclusione **success** (ci ha messo circa 12 minuti, build in `in_progress` a 4', 7' e 10' dallo start).

## Controlli dal vivo (user-agent browser, 1/1/2027)

| URL | HTTP | titolo |
|---|---|---|
| `/en/2027/01/venice-says-it-passed-300-million-annualized-the-pace-is-there-the-cash-is-another-matter/` | 200 | "Venice says it passed $300 million annualized: the pace is there, the cash is another matter" |
| `/en/2027/01/hermes-learns-from-short-chats-the-two-line-correction-no-longer-gets-lost/` | 200 | "Hermes learns from short chats: the two-line correction no longer gets lost" |
| `/en/2027/01/bitcoin-ends-2026-down-43-6-first-back-to-back-losing-year-and-etfs-change-sign/` | 200 | "Bitcoin ends 2026 down 43.6%: first back-to-back losing year, and ETFs change sign" |
| `/2027/01/venice-dice-di-aver-superato-i-300-milioni-annualizzati-ritmo-s%C3%AC-incasso-%C3%A8-unaltra-cosa/` | 200 | titolo italiano intatto |
| `/2027/01/hermes-impara-dalle-chat-brevi-la-correzione-di-due-righe-non-si-perde-pi%C3%B9/` | 200 | titolo italiano intatto |
| `/2027/01/bitcoin-chiude-il-2026-a-436-primo-doppio-anno-rosso-e-gli-etf-cambiano-segno/` | 200 | titolo italiano intatto |

hreflang e selettore lingua presenti sulla versione inglese (verificato su Hermes: `it-it`, `en-us`, `x-default` più link «Italiano»).

## Note

- Autocontrollo: `ls content/posts/2027-01-01-*.en.md` elenca i 3 file attesi (6 file `2027-01-01-*.md` in tutto, 3 italiani + 3 inglesi).
- Nessun problema riscontrato fuori dai file `content/posts/*.en.md`; nulla corretto a mano, nessun `PAUSA`/coda X coinvolta (job non X).
