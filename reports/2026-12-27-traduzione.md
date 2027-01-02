# Traduzione — 2026-12-27

Coda: 4 articoli del 2026-12-27 senza gemello inglese. Tradotti tutti e 4 (limite di 6 non raggiunto).

## Articoli tradotti

1. «Allineati a chi: il rapporto di OpenAI scritto anche per le macchine che verranno» → «Aligned with whom: OpenAI's report, written for the machines to come» — `/en/2026/12/aligned-with-whom-openais-report-written-for-the-machines-to-come/`
2. «Lo sceicco esce da World Liberty: il 49% passa a un trust americano» → «The sheikh exits World Liberty: the 49% goes to an American trust» — `/en/2026/12/the-sheikh-exits-world-liberty-the-49-goes-to-an-american-trust/`
3. «Hermes, la memoria si aggiorna a chat aperta e la micro-compaction va in pensione» → «Hermes memory updates inside an open chat, and micro-compaction retires» — `/en/2026/12/hermes-memory-updates-inside-an-open-chat-and-micro-compaction-retires/`
4. «Venice, il buyback compra e gli staker aprono l'uscita» → «Venice: the buyback buys, and stakers open the exit» — `/en/2026/12/venice-the-buyback-buys-and-stakers-open-the-exit/`

File creati: i quattro `content/posts/2026-12-27-*.en.md`, frontmatter con `date` 2026-12-27, `draft: false`, categorie inglesi (Philosophy of AI + AI; Crypto + Blockchain; Hermes + AI; Venice.ai + Crypto), `url:` sotto `/en/`, riga finale `*Verified sources: ...*` con testate, link e date identici all'italiano.

Nessun articolo saltato: nessuno ha `draft: true` e tutti superano 200 parole.

## Script link interni

`python3 scripts/lingua_link_inglesi.py --scrivi` eseguito prima del commit: 303 coppie it→en con percorso dichiarato, 0 link interni riscritti, nessuna modifica ai file esistenti.

## Commit e deploy

Commit locale creato: `b62707b feat(i18n): versione inglese di 4 articoli (2026-12-27)` (4 file, solo `content/posts/*.en.md`).

**Il push è bloccato**: in cron `git push origin main` viene rifiutato dalla policy (scrive su repository remoto senza utente presente per approvare). Il commit resta locale, in attesa che Kain lo spinga (o autorizzi `approvals.cron_mode: approve`). Di conseguenza il workflow `deploy.yml` non è stato innescato da questo commit: l'ultimo run è quello del commit `b64e87a` (articoli italiani del 27/12), `status: completed`, `conclusion: success`.

## Controlli dal vivo (2026-12-27, user-agent browser)

Pagine italiane: tutte e 4 rispondono `200` e contengono ancora il titolo italiano:
- `/2026/12/allineati-a-chi-il-rapporto-di-openai-scritto-anche-per-le-macchine-che-verranno/` → 200, titolo italiano ok
- `/2026/12/lo-sceicco-esce-da-world-liberty-il-49-passa-a-un-trust-americano/` → 200, titolo italiano ok
- `/2026/12/hermes-la-memoria-si-aggiorna-a-chat-aperta-e-la-micro-compaction-va-in-pensione/` → 200, titolo italiano ok
- `/2026/12/venice-il-buyback-compra-e-gli-staker-aprono-luscita/` → 200, titolo italiano ok

Pagine inglesi: tutte e 4 danno `404` online, come atteso, perché il commit non è ancora stato pushato.

Verifica sostitutiva con build Hugo locale (`hugo -d <scratch>`): le quattro pagine esistono esattamente ai quattro percorsi `/en/2026/12/...` dichiarati, con `<title>` inglese e hreflang `it-it` / `en-us` / `x-default` corretti.

## Da fare

Push del commit `b62707b` su `main` da parte di Kain; dopo il deploy online ripetere i quattro curl inglesi per confermare i `200`.
