# Traduzione — 2026-12-24

Coda: 3 articoli (tutti i `*.md` di `content/posts/` senza gemello `.en.md`), tutti tradotti in questo giro. Nessuno saltato (nessun `draft: true`, nessuno sotto le 200 parole).

## Articoli tradotti

| Titolo italiano | Titolo inglese | Percorso inglese |
|---|---|---|
| VVV sopra i 33 dollari: un miliardo in staking e il calendario di gennaio | VVV above $33: a billion in staking and the January calendar | /en/2026/12/vvv-above-33-a-billion-in-staking-and-the-january-calendar/ |
| Hermes 1.1.0 è la Marquee Release: video, più computer e l'SDK in beta | Hermes 1.1.0 is the Marquee Release: video, more computers and the SDK in beta | /en/2026/12/hermes-1-1-0-is-the-marquee-release-video-more-computers-and-the-sdk-in-beta/ |
| Il Tesoro apre la porta degli Stati: regola finale GENIUS e dodici mesi di ponte | The Treasury opens the door to the states: the final GENIUS rule and a twelve-month bridge | /en/2026/12/the-treasury-opens-the-door-to-the-states-the-final-genius-rule-and-a-twelve-month-bridge/ |

File creati:
- `content/posts/2026-12-24-venice-vvv-33-staking-miliardo.en.md`
- `content/posts/2026-12-24-hermes-v110-marquee.en.md`
- `content/posts/2026-12-24-crypto-treasury-genius-stati.en.md`

## Link interni

`python3 scripts/lingua_link_inglesi.py --scrivi` → 292 coppie it→en riconosciute, **0 link interni riscritti** in 0 articoli inglesi (nessun rimando interno da correggere in questo giro).

## Commit e deploy

- Commit `6b4ad75` — `feat(i18n): versione inglese di 3 articoli (2026-12-24)`, 3 file, 92 inserzioni.
- Push su `main` riuscito (`c54cdb8..6b4ad75`).
- Deploy GitHub Actions (`deploy.yml`) sullo SHA `6b4ad75`: **conclusion success** (controllato con `gh run list -L 1`; il run è rimasto `in_progress` per circa 8 minuti prima di chiudersi).

## Controlli dal vivo (curl con user-agent da browser)

Pagine inglesi:
- /en/2026/12/vvv-above-33-a-billion-in-staking-and-the-january-calendar/ → **200**, h1 «VVV above $33: a billion in staking and the January calendar»
- /en/2026/12/hermes-1-1-0-is-the-marquee-release-video-more-computers-and-the-sdk-in-beta/ → **200**, h1 «Hermes 1.1.0 is the Marquee Release: video, more computers and the SDK in beta»
- /en/2026/12/the-treasury-opens-the-door-to-the-states-the-final-genius-rule-and-a-twelve-month-bridge/ → **200**, h1 «The Treasury opens the door to the states: the final GENIUS rule and a twelve-month bridge»

Pagine italiane corrispondenti (URL letti dal sitemap `/it/sitemap.xml`):
- /2026/12/vvv-sopra-i-33-dollari-un-miliardo-in-staking-e-il-calendario-di-gennaio/ → **200**, h1 italiano presente
- /2026/12/hermes-1.1.0-è-la-marquee-release-video-più-computer-e-lsdk-in-beta/ → **200**, h1 italiano presente
- /2026/12/il-tesoro-apre-la-porta-degli-stati-regola-finale-genius-e-dodici-mesi-di-ponte/ → **200**, h1 italiano presente

Aggancio bilingue: su tutte e tre le pagine inglesi sono emessi `rel=alternate hreflang=it-it / en-us / x-default` con i percorsi corretti, e il selettore lingua rimanda all'italiano. Nessun `# ...` di primo livello nel corpo dei tre file inglesi (solo `##`).

## Note

- Tutto regolare: nessun errore di build, nessuna pagina mancante, niente da segnalare fuori dai file `.en.md`.
- Lavaggio: il report è in `reports/2026-12-24-traduzione.md` e, come gli altri report di questo periodo, resta non tracciato da git (i report non entrano nel commit di traduzione).
