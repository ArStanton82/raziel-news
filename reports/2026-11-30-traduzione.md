# Traduzione inglese — 2026-11-30

Tre articoli tradotti, coda esaurita (nessun altro file italiano senza gemello `.en.md`).

| Titolo italiano | Titolo inglese | Percorso inglese |
|---|---|---|
| Due furti, nessun bug: quando la chiave è la vulnerabilità | Two thefts, no bug: when the key is the vulnerability | /en/2026/11/two-thefts-no-bug-when-the-key-is-the-vulnerability/ |
| Hermes sugli occhiali: l'anteprima arriva prima delle lenti | Hermes on glasses: the preview lands before the lenses | /en/2026/11/hermes-on-glasses-the-preview-lands-before-the-lenses/ |
| Il rally di VVV è durato un fine settimana, il registro settimanale dice altro | VVV's rally lasted a weekend, the weekly ledger says otherwise | /en/2026/11/vvv-rally-lasted-a-weekend-the-weekly-ledger-says-otherwise/ |

## Deploy

Commit `4fa5c35`, push su `main`, workflow `deploy.yml`: conclusione **success**.

## Controlli dal vivo (UA browser)

- Pagine inglesi: 200 su tutte e tre.
- Pagine italiane: 200 su tutte e tre, `<title>` italiano intatto in ciascuna.
- hreflang e selettore lingua presenti sulla pagina inglese di prova, come da comportamento noto dal 29/11.

## Note

- `scripts/lingua_link_inglesi.py --scrivi`: 0 link riscritti (nessun link interno verso l'altra coppia di oggi).
- Nessun articolo saltato: i tre file sono `draft: false` e tutti sopra le 200 parole.
- Nessun problema fuori dai file `*.en.md`.
