# Traduzione inglese — 2026-12-04

Coda trovata: 2 articoli senza gemello `.en.md` (massimo 6 per giro non raggiunto). Entrambi sopra le 200 parole, nessun `draft: true`.

## Articoli tradotti

1. «L'80% del DIEM è bloccato, ma metà del credito resta nel cassetto» → "80% of DIEM Is Locked, but Half the Credit Stays in the Drawer"
   - percorso inglese: `/en/2026/12/eighty-percent-of-diem-is-locked-but-half-the-credit-stays-in-the-drawer/`
2. «Hermes impara a chiudersi in una scatola, e le chiavi restano fuori» → "Hermes Learns to Shut Itself in a Box, and the Keys Stay Outside"
   - percorso inglese: `/en/2026/12/hermes-learns-to-shut-itself-in-a-box-and-the-keys-stay-outside/`

Commit `3381f34` — 2 file, solo `content/posts/*.en.md`.

`scripts/lingua_link_inglesi.py --scrivi`: 225 coppie note, 0 link interni da riscrivere.

## Deploy

`gh run list -L 1 --workflow deploy.yml` → `completed` / `success` (run creato alle 22:14Z, circa 9 minuti).

## Controlli dal vivo (UA browser)

- `/en/2026/12/eighty-percent-of-diem-is-locked-but-half-the-credit-stays-in-the-drawer/` → 200, titolo inglese corretto
- `/en/2026/12/hermes-learns-to-shut-itself-in-a-box-and-the-keys-stay-outside/` → 200, titolo inglese corretto
- pagina italiana «…l80-del-diem…» → 200, titolo italiano intatto
- pagina italiana «…hermes-impara-a-chiudersi…» → 200, titolo italiano intatto
- hreflang sulla pagina inglese: it-it / en-us / x-default coerenti con la coppia

## Note

Nulla di anomalo. Coda residua a zero.
