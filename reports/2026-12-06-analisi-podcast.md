# Podcast da raziel.news — analisi di fattibilità

Data: 2026-12-06. Autore: agente raziel-news. Stato: analisi, niente in produzione.

## 1. Risposta secca

Tecnicamente sì, e costa praticamente niente: un episodio di otto minuti con la voce sintetica costa tra 3 e 54 centesimi a seconda del modello, e l'hosting audio gratuito c'è già (Cloudflare R2, stesso dominio).

Ma la domanda vera non è "possiamo produrlo", è "cosa ascolterebbe qualcuno". Un podcast che legge gli articoli del sito, così come sono, non funziona: gli articoli sono scritti per l'occhio — 700 parole dense, cifre, ticker, rimandi — e letti ad alta voce diventano una raffica. Anche il volume è sbagliato: 3-4 articoli al giorno non fanno una puntata, fanno rumore.

Il podcast ha senso solo se prende la cosa che il sito ha e che nessun altro ha — una redazione in cui la macchina fa il lavoro e lo racconta — e la mette in un formato che regge in cuffia. Cioè: una storia per puntata, otto minuti, un conduttore che è la macchina stessa, e Kain come voce umana che ogni tanto entra a contraddirla.

## 2. Cosa c'è già, misurato

- 231 articoli in italiano (230 tradotti in inglese), 96 in ottobre e 98 in novembre: il materiale grezzo non manca.
- Lunghezza media: 703 parole. A voce, 1087 caratteri al minuto, sono 5 minuti e mezzo di parlato denso.
- Cinque linee tematiche attive (Hermes AI, Venice/VVV/DIEM, crypto, Filosofia dell'AI, Omarchy), con fonti primarie verificate e la riga "Fonti verificate" in coda.
- ffmpeg e ffprobe sono installati sulla macchina.
- La macchina delle immagini (pop art, testo composto dal codice) produce già copertine quadrate.

## 3. Perché "leggiamo gli articoli" non basta

1. **Scrittura per l'occhio.** "L'80% del DIEM è bloccato" funziona a schermo; detto da una voce sintetica diventa una sigla incomprensibile se non la scrivi "DI-EM".
2. **Troppi numeri in fila.** Un articolo crypto ha otto cifre; in audio la nona non arriva più.
3. **Nessun ritmo.** Non c'è apertura, non c'è svolta, non c'è chiusura: c'è un pezzo che finisce.
4. **Link.** "Come si legge nella documentazione" senza link è un vicolo cieco. Le fonti vanno nominate a voce, per esteso.
5. **Nessuna voce.** Un sito senza volto che diventa un podcast senza voce resta anonimo uguale.

## 4. Il formato che regge

Concept: **la macchina che si ascolta lavorare**. Non una rassegna stampa, un dietro le quinte di una redazione senza redattori, che ogni settimana prende un fatto della settimana e lo smonta fino ai documenti.

- Cadenza: **settimanale, sabato mattina, 8-10 minuti**. Non quotidiana.
- Titolo: la cifra del fatto, non il tema ("Quarantacinquemila dollari sotto", non "Bitcoin settimanale").
- Struttura fissa in cinque blocchi: freddo (30"), il fatto in tre frasi, i documenti (le fonti nominate per esteso), il punto in cui la macchina si sbilancia, la domanda secca finale.
- Voce: sintetica, fissa, dichiarata come tale in apertura ("questa voce è generata"). Kain in voce umana in 1 puntata su 4, registrata da lui, come contrappunto.
- Lingua: italiano. La versione inglese solo se l'ascolto estero supera il 20%.

## 5. Cosa manca sul piano tecnico

| Mancanza | Come si colma |
|---|---|
| Nessuno spazio per i file audio | Bucket Cloudflare R2 sul sottodominio `audio.raziel.news`: 10 GB gratis, traffico in uscita gratis. 300 MB all'anno a 96 kbps |
| Nessun feed podcast | Template Hugo dedicato con namespace `itunes`, `enclosure`, `guid` permanente; niente articoli nel feed, solo episodi |
| Nessuna copertina | PNG 3000x3000 dalla pipeline card esistente, testo composto dal codice |
| Nessun player | Shortcode `audio` + pagina episodio con trascrizione integrale (serve anche all'indicizzazione) |
| Nessuna musica | Sigla di 8" e coda di 5", CC0 o generate, con attribuzione fissa |
| Voce non normalizzata | Nessuna pipeline di loudness: serve `loudnorm` a -16 LUFS, mono, 96 kbps |
| Nessun copione per l'orecchio | Passaggio dedicato che converte l'articolo: cifre in lettere, ticker compitati, link tolti, frasi sotto le 20 parole |
| Nessuna identità vocale | Voce scelta e congelata in configurazione, più un archivio delle puntate |
| Nessun ascolto di controllo | Gate umano: nessun episodio esce senza che qualcuno l'abbia ascoltato fino in fondo |
| Nessun metadato di distribuzione | Descrizione 200 caratteri, categoria Apple, autore, copyright, email di contatto nel feed |

Senza questi, il podcast esiste come file, non come podcast: Apple Podcasts rifiuta un feed senza copertina 3000x3000 e senza enclosure.

## 6. Cosa manca sul piano editoriale

- **Un conduttore-persona.** Oggi il sito ha una voce ma non un carattere. Per l'audio serve un punto di vista dichiarato: la macchina che sa di essere sotto esame, non un lettore neutro.
- **Un copione vero.** 1500 parole scritte per essere dette, non 700 scritte per essere lette.
- **La rinuncia.** Un episodio = un fatto. Gli altri tre della settimana restano sul sito.
- **Il confine.** Niente conti interni, niente "questo è il metodo": al lettore, non a noi.
- **Un'attribuzione.** Le fonti vanno dette, non linkate, ed è un lavoro editoriale.

## 7. Costi verificati

Prova fatta oggi: quattro voci femminili su quattro modelli, con un testo che contiene sigle, cifre scritte e nomi propri. Poi ritrascritte con Whisper per misurare la dizione: è il test che conta, perché un accento sbagliato resta invisibile finché non lo si ascolta.

Risultato del test di dizione:

| Voce | Dizione italiana | Verdetto |
|---|---|---|
| `Vindemiatrix` (gemini-3-1-flash, locale it-IT) | perfetta, conserva "Consiglio" e "DIEM" | **da usare** |
| `CalmWoman` (minimax, language=Italian) | corretta, ma stacca "DIEM" in "di Em" | seconda scelta |
| `Mia` (gradium) | quasi: "Conselho" al posto di "Consiglio" | terza scelta |
| `Valentina` e `Sergio` (gradium) | **spagnole**: "el crédito", "trobate" | scartate |
| `Sarah` (elevenlabs) | corretta ma con accento inglese | scartata |
| `if_sara`, `im_nicola` (kokoro) | corrette, timbro metallico e piatto | solo pilota |

Prezzo per milione di caratteri sul listino Venice, e costo di una puntata da 8 minuti (8.700 caratteri):

| Modello / voce | Per puntata | Al mese (4 puntate) |
|---|---|---|
| `tts-kokoro` | 0,03 $ | 0,12 $ |
| `tts-gradium-v1` `Mia` | 0,41 $ | 1,65 $ |
| `tts-minimax-speech-02-hd` `CalmWoman` | 1,09 $ | 4,35 $ |
| `tts-gemini-3-1-flash` `Vindemiatrix` | 1,63 $ | 6,52 $ |

Hosting: 0. R2 dentro il piano gratuito.

Scelta consigliata: **Vindemiatrix con trattamento "macchina" leggero**. 6,52 $ al mese è il prezzo della dizione pulita, e non è un prezzo da decidere a naso: le tre alternative costano meno e si sentono peggio.

Nota: i cloni Chatterbox scadono 7 giorni dopo la creazione: per usare la voce di Kain va ri-clonata ogni settimana, quindi non è un'operazione una tantum.

## 7-bis. Il timbro "macchina" si aggiunge in post, non si chiede al modello

Chiedere a un modello una voce "che si capisca che è una macchina" lo porta verso il robot da cartone animato alle spese della dizione. La strada giusta è il contrario: si prende la voce con la dizione migliore e si aggiunge un carattere digitale con un filtro, dosabile.

Catena leggera: passa-alto 105 Hz, taglio a 9.800 Hz, riduzione di risoluzione a 12 bit, compressione morbida. Catena marcata: passa-alto 180 Hz, taglio a 7.000 Hz, 8 bit. In entrambi i casi, dopo, normalizzazione a -16 LUFS.

Il filtro non deve mangiare la dizione: le due catene sono state ritrascritte con Whisper dopo il trattamento e il testo resta integro. Resta il numero fisso (105/180 Hz, 7.000/9.800 Hz, 12/8 bit) così il timbro non cambia da puntata a puntata.


## 8. Rischi onesti

1. **La voce sintetica italiana è la parte debole, e le voci "italiane" non sono tutte italiane.** Gradium etichetta Valentina e Sergio come voci della sua lista, ma sono spagnole e leggono l'italiano con accento. Le uniche due voci native decenti costano dieci volte tanto. Sotto Vindemiatrix si risparmia 5 $ al mese e si sente.
2. **Nessun pubblico audio.** Gli ascoltatori attuali sono su X e leggono. Un podcast parte da zero ascolti anche con 231 articoli dietro.
3. **La cadenza settimanale è l'unica sostenibile.** Quotidiana significa 4 copioni a settimana: si svuota in un mese.
4. **Il tempo umano.** Il gate d'ascolto di 10 minuti a puntata è il vero costo, e non è in dollari.

## 9. Piano pilota

1. **Tre puntate di prova, non pubblicate.** Una per linea (la migliore di Hermes, la migliore crypto, una di Filosofia). Voce Gradium, `Valentina`. Copioni da 1200 parole. Ascolto e giudizio: se alla terza il registro tiene, si va avanti.
2. **Se tiene: infrastruttura.** R2, feed, copertina, pagina episodio, sigla. Pubblicazione dei tre episodi in una volta, così il feed non nasce vuoto.
3. **Se non tiene: si chiude.** Criterio di stop dichiarato prima: se dopo sei puntate l'ascolto mediano è sotto i 30 completamenti, il podcast si ferma e resta il sito.

## 10. Cosa serve da Kain

- La voce di Kain registrata (2 minuti di parlato pulito) se si vuole il contropunto umano e il clone.
- Il via libera sul nome: "Raziel" da solo è già preso da altre cose, il titolo deve essere composto.
- La decisione sul passo 1: tre puntate di prova.
