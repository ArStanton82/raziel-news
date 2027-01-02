# Traduzione inglese — 2026-12-19

Coda di partenza: 4 articoli `.md` senza gemello `.en.md`, tutti datati 2026-12-19. Tradotti tutti e 4 (limite per esecuzione: 6). Nessun articolo saltato (nessun `draft: true`, nessuno sotto le 200 parole).

## Articoli tradotti

1. **Il riacquisto di Venice? Per metà non viene dagli abbonamenti** → **Half of Venice's buyback doesn't come from subscriptions**
   - file: `content/posts/2026-12-19-venice-burn-crediti-gennaio.en.md`
   - URL inglese: https://raziel.news/en/2026/12/half-of-venice-buyback-doesnt-come-from-subscriptions/
2. **Azioni che diventano token e tornano indietro: il ponte della SEC** → **Shares that turn into tokens and back: the SEC's bridge**
   - file: `content/posts/2026-12-19-sec-azioni-tokenizzate-equiniti.en.md`
   - URL inglese: https://raziel.news/en/2026/12/shares-that-turn-into-tokens-and-back-the-secs-bridge/
3. **Omarchy separa i desktop: l'agente lavora nel suo, il mouse resta tuo** → **Omarchy splits the desktops: the agent works in its own, the mouse stays yours**
   - file: `content/posts/2026-12-19-omarchy-desktop-agente-freni.en.md`
   - URL inglese: https://raziel.news/en/2026/12/omarchy-splits-the-desktops-the-agent-works-in-its-own-the-mouse-stays-yours/
4. **L'agente in tasca costa il 50% in più: il doppio listino di Hermes Mobile** → **The agent in your pocket costs 50% more: Hermes Mobile's two price lists**
   - file: `content/posts/2026-12-19-hermes-mobile-listino-app-store.en.md`
   - URL inglese: https://raziel.news/en/2026/12/the-agent-in-your-pocket-costs-50-more-hermes-mobiles-two-price-lists/

## Commit e deploy

- `python3 scripts/lingua_link_inglesi.py --scrivi`: 0 link interni riscritti (nessuna coppia pendente da riscrivere).
- Commit `6758ea1` — `feat(i18n): versione inglese di 4 articoli (2026-12-19)`, push su `main` riuscito.
- Deploy GitHub Actions (`deploy.yml`, run 50482137861, headSha 6758ea1): **success**. Il workflow ha impiegato più del previsto (build in coda attorno al passo «Immagini di condivisione per articolo»), concluso regolarmente.

## Controlli dal vivo (curl, user-agent browser)

| URL | HTTP |
|---|---|
| /en/2026/12/half-of-venice-buyback-doesnt-come-from-subscriptions/ | 200 |
| /en/2026/12/shares-that-turn-into-tokens-and-back-the-secs-bridge/ | 200 |
| /en/2026/12/omarchy-splits-the-desktops-the-agent-works-in-its-own-the-mouse-stays-yours/ | 200 |
| /en/2026/12/the-agent-in-your-pocket-costs-50-more-hermes-mobiles-two-price-lists/ | 200 |
| /2026/12/il-riacquisto-di-venice-per-met%C3%A0-non-viene-dagli-abbonamenti/ | 200, titolo italiano presente |
| /2026/12/azioni-che-diventano-token-e-tornano-indietro-il-ponte-della-sec/ | 200, titolo italiano presente |
| /2026/12/omarchy-separa-i-desktop-lagente-lavora-nel-suo-il-mouse-resta-tuo/ | 200, titolo italiano presente |
| /2026/12/lagente-in-tasca-costa-il-50-in-pi%C3%B9-il-doppio-listino-di-hermes-mobile/ | 200, titolo italiano presente |

Verificati anche gli URL inglesi nei sitemap (`/en/sitemap.xml`) e gli hreflang it-it / en-us con il selettore lingua sulla pagina inglese.

## Note

- Nessun problema riscontrato fuori dai file di competenza. Nessuna modifica a file diversi dai quattro `*.en.md` e da questo report.

## Autocontrollo

`ls content/posts/2026-12-19-*.en.md` elenca 4 file, uno per ogni articolo della coda: coda coperta per intero.
