# Traduzione — 2026-12-20

Coda di partenza: 4 articoli (i quattro `2026-12-20-*.md` senza gemello `.en.md`). Tradotti: 4.

## Articoli tradotti

| Titolo italiano | Titolo inglese | Percorso inglese |
|---|---|---|
| Canton attiva le firme post-quantum: la rete può, i wallet devono ancora migrare | Canton turns on post-quantum signatures: the network can, wallets still have to migrate | `/en/2026/12/canton-turns-on-post-quantum-signatures-wallets-still-have-to-migrate/` |
| Hermes Agent 1.0.8: 416 modifiche in un colpo, cinque test desktop passati in deroga | Hermes Agent 1.0.8: 416 changes at once, five desktop test shards waived | `/en/2026/12/hermes-agent-1-0-8-416-changes-five-desktop-test-shards-waived/` |
| La colpa sta nell'attività: quattro stati chiedono di trattare l'AI come la dinamite | The fault lies in the activity: four states want AI treated like dynamite | `/en/2026/12/the-fault-lies-in-the-activity-four-states-want-ai-treated-like-dynamite/` |
| DIEM, il lato di Venice che si misura in capacità: 79,8% in staking, 58% consumata | DIEM, the side of Venice measured in capacity: 79.8% staked, 58% consumed | `/en/2026/12/diem-the-side-of-venice-measured-in-capacity/` |

Categorie: `Filosofia dell'AI` → `Philosophy of AI` nel pezzo sui quattro stati; le altre restano Crypto/Blockchain, Hermes/AI, Venice.ai/Crypto. Tags tradotti dove sono nomi comuni (crittografia→cryptography, istituzioni→institutions, rilasci→releases, responsabilità→liability, stati-uniti→united-states, regolazione→regulation, diritto→law), invariati i nomi propri e i termini tecnici. Nessun articolo saltato: tutti non-draft e sopra le 200 parole.

Script `scripts/lingua_link_inglesi.py --scrivi`: 280 coppie con percorso dichiarato, 0 link interni da riscrivere (nessuna modifica prodotta).

## Commit e deploy

- Commit `f3c544f` — `feat(i18n): versione inglese di 4 articoli (2026-12-20)`, push su `main` riuscita (e163beb..f3c544f).
- Deploy `deploy.yml`, run 50619538187: **success**. La run ha impiegato più del previsto (lo step «Immagini di condivisione per articolo» è rimasto in corso alcuni minuti); attesa complessiva ~9 minuti prima della conclusione.

## Verifica dal vivo (curl con UA da browser)

Tutti 200:

- EN canton — 200; IT canton — 200, titolo italiano presente (`Canton attiva le firme post-quantum: la rete può, i wallet devono ancora migrare`)
- EN hermes — 200; IT hermes — 200, titolo italiano presente (`Hermes Agent 1.0.8: 416 modifiche in un colpo, cinque test desktop passati in deroga`)
- EN quattro stati — 200; IT quattro stati — 200, titolo italiano presente (`La colpa sta nell'attività: quattro stati chiedono di trattare l'AI come la dinamite`)
- EN venice/diem — 200; IT venice/diem — 200, titolo italiano presente (`DIEM, il lato di Venice che si misura in capacità: 79,8% in staking, 58% consumata`)

Titoli inglesi dal vivo corretti per tutti e quattro.

## Altro

Nessun problema riscontrato. Nel working tree ci sono file non tracciati estranei a questo giro (a.htm, ct.htm, hf.json, cache/, report di altri job): non sono stati toccati e non sono entrati nel commit, che contiene solo i quattro `.en.md` in `content/posts/`.
