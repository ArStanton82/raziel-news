# Traduzione inglese — 2027-01-02

Coda di partenza: 4 articoli, tutti quelli pubblicati oggi (`2027-01-02-venice-bruciato-dicembre-composizione.md`, `2027-01-02-omarchy-macchina-condivisa-chi-apre-disco.md`, `2027-01-02-hermes-v113-catalogo-agenti.md`, `2027-01-02-crypto-bitcoin-iran-47000.md`). Tutti tradotti, nessuno saltato (nessun `draft: true`, tutti sopra le 200 parole). Coda esaurita: nessun altro `content/posts/*.md` senza gemello `.en.md`.

## Articoli tradotti (4)

1. «Il bruciato record di dicembre è per due terzi automatico: i numeri dietro il primato di Venice» → "December's record burn is two-thirds automatic: the numbers behind Venice's record"
   - file: `content/posts/2027-01-02-venice-bruciato-dicembre-composizione.en.md`
   - percorso inglese: `/en/2027/01/december-record-burn-is-two-thirds-automatic-the-numbers-behind-venices-record/`
   - categories `["Venice.ai", "Crypto"]`, tags invariati (`Venice`, `VVV`, `buyback`, `burn`, `staking`).

2. «Omarchy apre la macchina a più persone: chi apre il disco, chi amministra» → "Omarchy opens the machine to more people: who unlocks the disk, who administers"
   - file: `content/posts/2027-01-02-omarchy-macchina-condivisa-chi-apre-disco.en.md`
   - percorso inglese: `/en/2027/01/omarchy-opens-the-machine-to-more-people-who-unlocks-the-disk-who-administers/`
   - categories `["Omarchy"]`, tags con «portachiavi» → `keyring`, `quattro` (ramo) e i nomi propri invariati.

3. «Hermes 1.1.3: 1.691 PR in quattro giorni e un catalogo di agenti da aggiungere con un clic» → "Hermes 1.1.3: 1,691 PRs in four days and an agent catalogue you add with one click"
   - file: `content/posts/2027-01-02-hermes-v113-catalogo-agenti.en.md`
   - percorso inglese: `/en/2027/01/hermes-1-1-3-1-691-prs-in-four-days-and-an-agent-catalogue-you-add-with-one-click/`
   - categories `["Hermes", "AI"]`, tags invariati.

4. «Bitcoin sotto 47mila dollari con l'Iran: 337 milioni di liquidazioni in quattro ore» → "Bitcoin below $47,000 with Iran: $337 million liquidated in four hours"
   - file: `content/posts/2027-01-02-crypto-bitcoin-iran-47000.en.md`
   - percorso inglese: `/en/2027/01/bitcoin-below-47-000-with-iran-337-million-liquidated-in-four-hours/`
   - categories `["Crypto", "Blockchain"]` (l'italiano ha `["Crypto", "Bitcoin"]`: come per il pezzo del 1/1, «Bitcoin» non è una categoria della tassonomia inglese del sito), tags con «liquidazioni» → `liquidations`.

## Script dei link

`python3 scripts/lingua_link_inglesi.py --scrivi`: 322 coppie italiano→inglese con percorso dichiarato, 0 link interni riscritti in 0 articoli inglesi (nessuna modifica da includere nel commit).

## Commit e deploy

- commit `36a9317` — `feat(i18n): versione inglese di 4 articoli (2027-01-02)`, 4 file, push su `main` riuscito.
- deploy GitHub Actions (workflow `deploy.yml`, run 53291345890, head `36a93178`): conclusione **success**, build in 8m51s (rimasto `in_progress` ai controlli a circa 3', 6', 8' e 10' dallo start).

## Controlli dal vivo (user-agent browser, 2/1/2027)

| URL | HTTP | titolo |
|---|---|---|
| `/en/2027/01/december-record-burn-is-two-thirds-automatic-the-numbers-behind-venices-record/` | 200 | "December's record burn is two-thirds automatic: the numbers behind Venice's record" |
| `/en/2027/01/omarchy-opens-the-machine-to-more-people-who-unlocks-the-disk-who-administers/` | 200 | "Omarchy opens the machine to more people: who unlocks the disk, who administers" |
| `/en/2027/01/hermes-1-1-3-1-691-prs-in-four-days-and-an-agent-catalogue-you-add-with-one-click/` | 200 | "Hermes 1.1.3: 1,691 PRs in four days and an agent catalogue you add with one click" |
| `/en/2027/01/bitcoin-below-47-000-with-iran-337-million-liquidated-in-four-hours/` | 200 | "Bitcoin below $47,000 with Iran: $337 million liquidated in four hours" |
| `/2027/01/il-bruciato-record-di-dicembre-%C3%A8-per-due-terzi-automatico-i-numeri-dietro-il-primato-di-venice/` | 200 | titolo italiano intatto |
| `/2027/01/omarchy-macchina-condivisa-chi-apre-disco/` | 200 | titolo italiano intatto |
| `/2027/01/hermes-1.1.3-1.691-pr-in-quattro-giorni-e-un-catalogo-di-agenti-da-aggiungere-con-un-clic/` | 200 | titolo italiano intatto |
| `/2027/01/bitcoin-sotto-47mila-dollari-con-liran-337-milioni-di-liquidazioni-in-quattro-ore/` | 200 | titolo italiano intatto |

Controlli di corredo sulla pagina inglese del pezzo Bitcoin: `hreflang` presenti (`it-it`, `en-us`, `x-default` verso la pagina italiana) e `<h1>` in inglese. URL italiani ricavati dal sitemap live (`/it/sitemap.xml`).

## Anomalie

Nessuna. Build locale di prova (`hugo -d` in cache, fuori repository) riuscita, 4 pagine inglesi generate ai percorsi dichiarati.
