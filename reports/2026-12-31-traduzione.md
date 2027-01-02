# Traduzione inglese — 2026-12-31

## Articoli tradotti (3)

1. «VVV chiude dicembre a quasi +60% e conta i giorni al taglio delle emissioni» → «VVV closes December near +60% and counts down to the emission cut»
   - file: `content/posts/2026-12-31-venice-vvv-dicembre-taglio-emissioni.en.md`
   - percorso inglese: `/en/2026/12/vvv-closes-december-near-60-and-counts-down-to-the-emission-cut/`

2. «Hermes impara a riconoscere la lingua: TinyASR prende il posto di Whisper» → «Hermes learns to recognise the language: TinyASR takes over from Whisper»
   - file: `content/posts/2026-12-31-hermes-tinyasr-75-lingue.en.md`
   - percorso inglese: `/en/2026/12/hermes-learns-to-recognise-the-language-tinyasr-takes-over-from-whisper/`

3. «Bitcoin risale a 51mila dollari mentre cinque agenzie mettono le curve da 256 bit fuori norma» → «Bitcoin climbs back to $51,000 as five agencies put 256-bit curves out of standard»
   - file: `content/posts/2026-12-31-crypto-bitcoin-51mila-pqc.en.md`
   - percorso inglese: `/en/2026/12/bitcoin-climbs-back-to-51-000-as-five-agencies-put-256-bit-curves-out-of-standard/`

Coda: 3 articoli senza gemello inglese, tutti tradotti in questo giro; nessun articolo saltato (nessun `draft: true`, tutti sopra le 200 parole).
`scripts/lingua_link_inglesi.py --scrivi`: 315 coppie it→en con percorso dichiarato, 0 link interni riscritti in 0 articoli inglesi (nessuna modifica da includere).
Autocontrollo: `ls content/posts/2026-12-31-*.en.md` elenca 3 file, uno per articolo della coda.

## Commit e deploy

- Commit locale: `d57333c` — `feat(i18n): versione inglese di 3 articoli (2026-12-31)` (3 file, 88 inserzioni).
- **Push bloccato dalla policy dei job cron**: `git push origin main` viene rifiutato dal sistema (scrittura su repository remoto in cron senza approvazione). Il commit resta su `main` locale, in attesa che Kain faccia il push.
- Ultimo deploy su GitHub Actions (10:30 UTC, commit `aa5fbe2`, solo articoli italiani del 31/12): `success`. Per il commit delle traduzioni il deploy non è partito, perché il push non è avvenuto.

## Verifica dal vivo (UA browser, 31/12/2026)

Pagine italiane:
- `/2026/12/vvv-chiude-dicembre-a-quasi-60-e-conta-i-giorni-al-taglio-delle-emissioni/` → 200, titolo italiano presente
- `/2026/12/hermes-impara-a-riconoscere-la-lingua-tinyasr-prende-il-posto-di-whisper/` → 200, titolo italiano presente
- `/2026/12/bitcoin-risale-a-51mila-dollari-mentre-cinque-agenzie-mettono-le-curve-da-256-bit-fuori-norma/` → 200, titolo italiano presente

Pagine inglesi: tutte e tre 404, come atteso — le versioni inglesi esistono solo nel commit locale e non sono ancora state spinte né costruite.

## Cosa resta da fare

- Push del commit `d57333c` su `origin/main` (lo fa Kain), poi il deploy GitHub Actions costruirà le tre pagine `/en/...`. Dopo il push vale la pena ricontrollare i tre URL inglesi: devono dare 200.
