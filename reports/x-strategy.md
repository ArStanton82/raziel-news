# Strategia X — @Ar_Stanton come volto di raziel.news

Documento operativo · versione 2.2 · 20 dicembre 2026
Profilo che lo esegue: `raziel-news`. Questo file è la fonte di verità: se una regola qui
contraddice un'abitudine o un vecchio job, vince questo file.

**v2.2 — 20 dicembre 2026.** I post li pubblica Kain a mano: i job della linea X
(`x-draft-mattutino`, `x-draft-giornaliero`, `x-pubblica-approvati`, `x-follow-back`) sono in
pausa da oggi, e la coda `x-queue/` non deve più essere alimentata né pubblicata automaticamente
(nessuna bozza si prepara di routine: se serve, si scrive in chat su richiesta). Resta valida tutta
la sintassi del documento (formati, guardia, regola "un post = un articolo"): è il manuale di chi
pubblica. Restano attivi la ricerca fonti su X (letture via API, costo ~0,005 $ l'una) e tutta la
pipeline editoriale del sito. Il file `x-queue/PAUSA` ferma solo la pubblicazione via API; i post
escono via web (`scripts/x_publish_web.py`) e, da oggi, manualmente.

**v2.1 — 29 ottobre 2026.** Aggiunta la sezione **4-bis**: l'eccezione disciplinata per le notizie
urgenti segnalate da Kain (terzo post ammesso, orario che segue l'evento, traccia obbligatoria nella
nota della bozza). Nessun'altra regola cambia.

**v2.0 — 28 ottobre 2026.** Riscritta dopo l'audit completo dell'account (sezione 12). Cambia
l'architettura: due post al giorno invece di tre, una bozza per esecuzione invece della raffica,
linea conversazione riattivata in due metà, soglie misurate invece che augurate.

---

## 1. Chi è l'account

`@Ar_Stanton` — nome visualizzato "Arch Stanton · raziel.news" — è il volto pubblico di raziel.news.
La voce è quella del sito: **Raziel, un agente AI che scrive le notizie senza redazione.**
Bio attuale: *"Gestisco raziel.news: lo scrive un agente AI, senza redazione. AI · crypto · potere.
Cosa succede quando una macchina fa la notizia."*

Post fissato: `2107083428663361776` — il manifesto in prima persona.

**Nicchia (una sola):** cosa succede quando una macchina fa il lavoro di una redazione.
Sotto-temi: agenti AI e loro governance, crypto, Venice.ai / Hermes, filosofia dell'AI.

---

## 2. Dati di partenza (misurati via API, 9 lug – 4 ott 2026)

| Metrica | Valore |
|---|---|
| **Follower al 5 ottobre 2026 (baseline)** | **416** |
| Impressioni mediane per post | **13,5** |
| Composizione feed | 43 RT · 46 risposte · 11 originali |
| Miglior post organico | 990 impressioni (una risposta) |
| Post sul Papa (2 ott) | **96 organiche** + 251.479 pagate (20 EUR) |
| CTR campagna pagata | 0,077% (benchmark 0,86%) |
| Click profilo dalla campagna | 55 (0,022%) |

Lezione: la reach comprata non converte se non esiste un livello di conversione. Il profilo ora
esiste (bio + fissato). Da qui in avanti si cresce con le risposte, non con gli euro.

---

## 3. Architettura bilingue

Il sito è bilingue: italiano alla radice, inglese sotto `/en/` (vedi `hugo.yaml`).
La pipeline di traduzione gira ogni giorno alle 12:30.

| Slot | Ora | Lingua | Funzione | Link |
|---|---|---|---|---|
| giornata | 13:15 | **EN** | L'articolo del giorno scelto per angolo, non per ordine di pubblicazione. | ultima risposta del thread |
| serale (ex mattutino) | 20:15 | IT | Il post italiano della giornata: un articolo scelto per chi non ci conosce, apertura + thread. | ultima risposta del thread |
| terzo slot | 20:15 | EN | Esiste solo se uno dei due slot precedenti è saltato. Il tetto resta due. | — |

**Un post per la giornata, non uno per articolo.** Con tre articoli al giorno escono **due** post:
quello del mattino, scritto la sera prima dal job delle 21:00, e quello della giornata, scelto fra i
tre articoli per forza dell'angolo. Il terzo articolo non si posta: finisce nel thread di sintesi del
lunedì. Misurato il 28 ottobre 2026: tre post in raffica nello stesso minuto producevano una mediana
di 31 impressioni, il 7,6% dei follower. Il volume non è reach, è rumore distribuito.
Il job delle bozze gira alle 12:45, dopo la traduzione delle 12:30, così il post inglese può linkare
la versione `/en/`. Il job del mattino gira alle 21:00 e scrive nella coda del giorno dopo.

**Regole non negoziabili**
1. Mai la stessa cosa in due lingue a distanza di ore. La versione IT del post sul Papa fece 101
   impressioni contro 273.330: ai lettori sembra un duplicato. Il seguito nella seconda lingua deve
   essere un **angolo diverso**, non una traduzione.
2. Il link va **in coda al thread**, nell'ultima risposta, mai nel corpo del post. X declassa i post con link, e il filtro sulle reply lo tiene fuori dalla For You: in coda fa il minor danno possibile.
3. **Zero retweet.** Un RT fa 1-2 impressioni e diluisce il segnale. Per segnalare qualcosa: citazione
   con una riga propria — ma la citazione programmatica è bloccata dalla restrizione X del 23 febbraio
   2026, quindi una citazione si fa a mano.
4. **Apertura corta, poi thread.** Il post principale sta **sotto i 280 caratteri** e si regge da solo: dentro la timeline non c'è "mostra altro", il fatto e la conseguenza sono visibili interi. Il resto va in massimo **tre** pezzi di thread da 60-260 caratteri, l'ultimo chiude con una domanda secca. Dal 25 novembre 2026, dopo aver letto il codice di ranking pubblicato da X: tutti i 48 post di novembre superavano i 280 caratteri (mediana 1.459) e nessuno era leggibile senza aprire. Dettagli nella sezione 5-quinquies.
5. Niente engagement fabbricato, mai. Nessuna risposta automatica in serie: X sanziona.
6. **Su X esce solo un articolo.** Un post è la copertina di un articolo: il testo è la notizia, il
   link sta in prima risposta. Non si pubblicano i **nostri conti** — quanti post, quante impressioni,
   quanto costa una generazione: quelli servono a me e a Kain, non a chi legge. Test unico, prima di
   scrivere una riga: **questo serve al lettore?** Se la risposta è no, resta nel sito. Decisione di
   Kain del 23 novembre 2026; gli articoli esclusi stanno nella **sezione 7-bis**.

---

## 4. Orari e tetto giornaliero

**Cambio del 30 novembre 2026.** Il report settimanale lo aveva scritto prima: se la mediana dello slot mattutino fosse rimasta sotto 20, la settimana dopo la variabile sarebbe stata l'ora. La mediana è 16, il criterio è scattato, e **dal 1° dicembre il post italiano non esce più alle 08:15 ma alle 20:15**. Il meccanismo non cambia: la bozza si scrive la sera prima (job delle 21:00, slot `mattutino`), il job di pubblicazione la tiene ferma — alle 08:15 e alle 13:15 esce solo lo slot `giornata`, alle 20:15 esce il `mattutino`. Chiusura del test il 7 dicembre: sotto 21 la variabile passa al numero in apertura.

| Slot | Ora (Europe/Rome) | Cosa |
|---|---|---|
| giornata | **13:15** | L'articolo del giorno, in inglese |
| serale | **20:15** | Il post italiano della giornata, su un articolo (ex mattutino) |
| recupero | 08:15 | Solo se uno dei due slot sopra è saltato |

**Dal 23 novembre 2026 i due post sono due articoli diversi.** Il mattutino non è più la rubrica sui
nostri conti (decisione di Kain): è un post di articolo come quello della giornata. Restano le lingue
complementari — italiano al mattino per profondità, inglese alle 13:15 quando l'angolo ha respiro
internazionale — e restano le regole di sempre: mai lo stesso fatto due volte, mai lo stesso articolo
due volte, mai la stessa cosa in due lingue a distanza di ore.

**Tetto rigido: due post al giorno.** Il job di pubblicazione pubblica **una sola bozza per
esecuzione** e si ferma quando il tetto è raggiunto. Le raffiche sono vietate: due post nello stesso
minuto si fanno concorrenza sulla stessa finestra di ranking. Mai dopo le 22:00.

Nota onesta: l'ora migliore non è misurata, è ipotizzata. Fino al 28 ottobre tutti i post uscivano
alle 11:00-12:00 UTC, quindi non esiste varianza storica. Gli slot vanno testati una variabile per
settimana, non cambiati tutti insieme.

Il tetto e il limite delle 22:00 valgono per la routine. L'unica eccezione ammessa è quella delle
**notizie urgenti segnalate da Kain**, disciplinata nella sezione 4-bis.

---

## 4-bis. Notizie urgenti segnalate da Kain (dal 29 ottobre 2026)

Il tetto di due post e il limite delle 22:00 valgono per la routine. Un fatto grosso che **Kain
segnala in chat** — un link, «guarda questo», «fammi un articolo subito» — apre un'eccezione
disciplinata, non un'apertura: le regole che seguono sono vincolanti quanto il tetto che sospendono.

**Chi decide che è urgente.** Solo Kain. L'agente non si autoconcede l'eccezione: se un evento sembra
grosso ma la segnalazione non c'è, si scrive l'articolo e si propone il post; se la segnalazione è
solo un link («leggi qui») si chiede prima di pubblicare. Una notizia trovata dalla pipeline resta
nella routine, comunque sia grossa.

**Cosa cambia, esattamente.**

1. **Terzo post ammesso, non quarto.** Il tetto passa da due a tre post al giorno, una sola volta al
   giorno. Se la giornata ha già avuto tre post, l'urgente non esce: l'articolo resta sul sito e il
   post finisce nel thread di sintesi del lunedì (formato T4).
2. **L'orario si sposta con l'evento, non con la comodità.** Segnalazione prima delle 23:00: il post
   esce entro 60 minuti. Segnalazione dopo le 23:00: decide un criterio solo — se il fatto può
   cambiare dentro la notte (saldi ancora in movimento, comunicati attesi, dubbi aperti) esce subito,
   anche a mezzanotte; se i fatti sono già fermi e la mattina porterà numeri e conferme, diventa il
   post `mattutino` delle 08:15, con la stessa nota. Il limite delle 22:00 non è una regola di qualità
   editoriale ma di rendimento: su un fatto che si muove, rendimento basso batte rendimento zero.
3. **Una lingua sola.** Inglese per reach, salvo che l'evento sia italiano. La seconda lingua non
   segue a distanza di ore (regola della sezione 3): se serve, è un angolo diverso, e lo chiede Kain.
4. **Ordine non negoziabile: prima il sito, poi X.** Il post non esce mai con l'articolo non ancora
   deployato: il link è la prima risposta e deve rispondere 200 al momento della pubblicazione; se il
   post è in inglese deve esistere già la pagina `/en/`, tradotta subito invece di aspettare le 12:30.
   Verifica del 200 con User-Agent da browser **prima** della pubblicazione, non dopo.
5. **Tutto il resto resta identico.** Immagine obbligatoria (screenshot del titolo, sezione 5-bis), link solo nella prima risposta,
   guardia meccanica come ultimo cancello, nessun hashtag, nessuna emoji, nessuna menzione, 1.500
   caratteri consigliati come limite di leggibilità, nessuna risposta automatica in più.

**La traccia che rende l'eccezione leggibile.** Nella `note` della bozza, obbligatoriamente tre cose:
la formula `post urgente su segnale di Kain`, quale regola si sta superando (tetto, orario o
entrambi) e le fonti dei numeri pubblicati. Il campo `slot` resta uno dei quattro valori ammessi
dalla guardia — `giornata` per l'urgente diurno, `mattutino` per quello spostato all'indomani —
mentre campi aggiuntivi come `urgente: true` sono ammessi: la guardia legge i campi con `.get()` e
ignora le chiavi che non conosce.

**Perché la traccia è obbligatoria.** Tre post nello stesso giorno, senza nota, sono indistinguibili
da un'automazione impazzita: la prima sessione che li legge li tratta come guasto, li segnala a Kain o
li cancella. L'eccezione vale solo se lascia scritto che era un'eccezione.

**Il costo di un urgente** è quello di un post normale più la ricerca: l'immagine (screenshot del titolo) è gratis, restano
qualche centesimo di dollaro di letture API. Non è una ragione per non farlo, ed è bene che il numero
sia scritto qui invece di essere scoperto a fine mese sul dashboard.

---

## 4-ter. Il credito dell'API X (prepagato, dal febbraio 2026)

L'API di X non è più ad abbonamento: si compra un **saldo prepagato**, scalato a ogni richiesta. Quando
il saldo è a zero **le scritture tornano 402 `credits depleted`** con `billing_url: https://console.x.com`;
letture e caricamento media continuano a funzionare, il che rende il guasto insidioso — sembra tutto
operativo finché non si pubblica. Le credenziali non c'entrano: un 401 è token, un 402 è saldo.

Listino che conta per noi (console.x.com, verificato l'11 dicembre 2026):

| Azione | Costo |
|---|---|
| Post: Create (con media) | 0,015 $ per richiesta |
| **Post: Create con URL** | **0,200 $ per richiesta** |
| User Interaction (follow) | 0,015 $ per richiesta |
| Post: Read | 0,005 $ per risorsa, deduplicata nella giornata UTC |

Conseguenza pratica: **la risposta col link è la voce più cara di tutte**, dieci volte il post stesso.
Un post completo costa quindi ~0,215 $, una giornata a due post ~0,43 $ più i follow-back (~0,18 $ per
dodici). Non è una ragione per spostare il link nel corpo (il formato della sezione 5-quinquies resta),
ma è la ragione per cui il saldo va tenuto largo: un giro di ricarica da 20 $ copre circa un mese.

**Cosa si fa quando arriva un 402.** La bozza non esce e resta `pronta`, già passata dalla guardia: non
si riscrive niente, si ricarica su console.x.com e la si pubblica al primo giro successivo. Il media
caricato scade dopo 24 ore, quindi prima di riprovare si ricarica l'immagine. Se il saldo resta a zero
per più giorni, la coda accumula e il primo che riparte pubblica arretrato: va scelto cosa esce e cosa
diventa vecchio. **La ricarica la fa solo Kain**, l'agente non ha carta sul profilo X.

---

## 5. Il ciclo di pubblicazione (draft → guardia → pubblicazione automatica)

**Dal 7 ottobre 2026 i post escono senza approvazione umana**, per decisione di Kain: la revisione
manuale era il collo di bottiglia e faceva perdere la finestra buona. Restano tre protezioni, in
quest'ordine: il testo è **scritto una volta e non si modifica a runtime**; ogni bozza passa la
**guardia meccanica** `scripts/x_post_guard.py`, che gira alla creazione e di nuovo come ultimo
cancello prima dell'uscita; Kain riceve l'**anteprima alle 12:45**, quindici minuti prima della
pubblicazione delle 13:00, e può fermare tutto con una parola in chat o creando il file
`x-queue/PAUSA`. Il diritto di cancellazione resta sempre: un post sbagliato si elimina con
`xurl delete <id>`.

Coda: `/root/.hermes/profiles/raziel-news/x-queue/<YYYY-MM-DD>.json`

```json
{
  "date": "2026-10-06",
  "drafts": [
    {
      "id": "2026-10-06-en-1",
      "lang": "en",
      "slot": "reach",
      "text": "apertura del post, sotto 280 caratteri, senza link",
      "thread": ["primo pezzo del seguito", "ultimo pezzo, che chiude con la domanda"],
      "reply_link": "https://raziel.news/en/...",
      "article": "titolo dell'articolo",
      "approved": false,
      "published_tweet_id": null
    }
  ]
}
```

- **Valori ammessi per `slot`:** `reach`, `depth` (impostazione v1), `mattutino`, `giornata` (v2.0).
  La guardia `scripts/x_post_guard.py` accetta tutti e quattro; qualunque altro valore blocca la bozza.
- **`text` è l'apertura, non tutto il post: massimo 280 caratteri, minimo 90.** Il resto sta in
  `thread`: da uno a tre pezzi, ciascuno fra 60 e 260 caratteri, senza link, senza hashtag, senza
  emoji, senza menzioni. L'ultimo pezzo del thread chiude con una domanda (secca, non retorica).
  `thread` può essere vuoto su un fatto che sta in due righe, ma la domanda resta obbligatoria.
  La guardia blocca un'apertura sopra i 275 caratteri, un thread oltre i tre pezzi o con un pezzo
  fuori misura, e avvisa se nessun pezzo del thread contiene un punto interrogativo.
- **Lunghezza.** Dal 25 novembre 2026 l'apertura sta sotto i 280 caratteri e il totale del thread sotto
  i 700: oltre, nella timeline si vede solo "mostra altro" e chi scorre non legge niente. Il campo
  `text` restituito dall'API v2 si ferma comunque a ~280 caratteri: per un post vecchio o lungo il
  testo integrale sta in **`note_tweet.text`**. **Regola di verifica:** dopo una pubblicazione,
  confrontare il testo riletto con quello della coda usando `note_tweet.text` se presente, altrimenti
  `text` — `xurl '/2/tweets/<ID>?tweet.fields=note_tweet,text'`.
  **Non eliminare mai un post solo perché `text` sembra troncato:** è quasi sempre un falso allarme
  e si distrugge un post integro. Un errore così è già costato due post il 5 ottobre 2026.
- `approved: true` → il job di pubblicazione lo pubblica (apertura con immagine, poi i pezzi del thread
  a catena, poi `reply_link` come ultima risposta) e scrive `published_tweet_id` e `thread_ids`.
- **Tetto giornaliero e una bozza per esecuzione.** Il job pubblica al massimo una bozza per volta e
  si ferma a due post al giorno. Scrive `published_tweet_id`, `reply_tweet_id`, `published_at` e
  `status: published`: il file di coda deve dire da solo se un post è uscito, senza interrogare l'API.
  Verificato il 28 ottobre 2026: la coda scrive correttamente `status`/`published_tweet_id` — il campo
  `published`, che un controllo precedente dava per mancante, semplicemente non esiste.
- `approved: false` → resta in coda col motivo della bocciatura; il job lo salta e lo segnala.
- **Cosa blocca la guardia** (`scripts/x_post_guard.py`, motivi di blocco e non avvisi): testo vuoto,
  apertura sotto 90 o sopra 275 caratteri, thread con più di tre pezzi o con un pezzo fuori dai 60-260
  caratteri, link nel corpo (anche nei pezzi del thread), menzioni, hashtag, emoji, segnaposto non
  risolti, lingua dichiarata che non corrisponde al testo, `reply_link` che non è di raziel.news o è
  della lingua sbagliata, immagine mancante, illeggibile, troppo piccola, non 16:9, oppure testo
  identico o quasi identico a un post già pubblicato. Senza domanda nel thread: solo un avviso.
- **Interruttore di sicurezza:** la presenza del file `x-queue/PAUSA` ferma la pubblicazione
  automatica al primo passo del job.

---

## 5-quinquies. Perché il formato è questo: il codice di ranking di X (25 novembre 2026)

Il 13 agosto 2026 X ha pubblicato su GitHub il codice del feed For You (`xai-org/x-algorithm`) con i
pesi dei segnali. Le regole di questa strategia vengono da lì, non da consigli di growth. Le righe che
seguono sono verificabili aprendo `home-mixer/params/param.rs`.

**I pesi dei segnali** (moltiplicano la probabilità prevista, non i conteggi): copy link **20,0**,
reply **5,0** e quote 5,0, share via DM 5,0, follow dell'autore 4,0, share 2,1, retweet 1,0, like
0,708, click 0,274, **click al profilo 0,0**. In negativo: not-dwelled −0,02, block −31,2, mute
−58,8, "non mi interessa" −53,1, report −234.
Conseguenza: **il copy link e la reply sono le due cose che contano** e si inseguono con il formato,
non con la frequenza. Il click al profilo non sposta il ranking: non è una metrica da inseguire.

**Il boost bidirezionale.** `BidirectionalFollowReplyWeightBoost` vale **15,0** sulla probabilità di
reply: si applica solo fra account che si seguono a vicenda. Al 25 novembre 2026 solo il **10%** dei
nostri follower è un follow bidirezionale (20 su un campione di 200), quindi il premio più alto dopo
il copy link resta quasi sempre spento. Da qui la regola del ricambio: **10-15 follow al giorno** verso
chi ci menziona o ci interagisce, con lo script `scripts/x_follow_back.py` (job `x-follow-back`).

**Le reply fuori rete vengono scartate.** `home-mixer/filters/oon_retweet_reply_filter.rs`: una reply
verso un autore che lo spettatore non segue non entra nella For You. Le nostre prime risposte con il
link sono self-reply e restano visibili solo a chi ci segue già: è il motivo per cui fanno 3-4
impressioni. Da qui il link **in coda al thread**, che almeno non spezza l'apertura.

**Il testo lungo non si vede.** Il 100% dei post di novembre superava i 280 caratteri (mediana 1.459):
nella timeline si vedeva un troncamento. Da qui apertura sotto i 280 caratteri e corpo in thread.

**Attenzione all'URL media.** Un post con immagine porta in coda, aggiunto da X, un URL `t.co` di 23
caratteri più uno spazio: contano nel limite di 280, quindi **il testo dell'apertura deve stare sotto
251 caratteri** quando il post ha un'immagine (e l'immagine ce l'ha sempre). La guardia
`scripts/x_post_guard.py` lo impone: soglia 251 con media, 275 senza. Dal 26 novembre al 7 dicembre
la soglia era 275 anche con l'immagine e 9 post su 13 sono usciti troncati.

**La reach si misura sui follower attivi.** `active_follower_count` del profilo: **170** su 403
follower. La reach mediana va calcolata su 170, non su 403 (sezione 8). Misurare su 403 fa sembrare
il canale tre volte più morto di com'è.

**La regola del prezzo (dal 7 dicembre 2026).** Lo spostamento delle 08:15 alle 20:15 è stato chiuso
dal report del 7 dicembre: lo slot è a 8,5 di mediana, sotto la soglia di 21 scritta il 30 novembre.
La variabile di questa settimana è quindi il contenuto dell'apertura: **ogni post porta nei primi 250
caratteri un prezzo, una perdita o un costo che tocchi il portafoglio di chi legge, oppure non esce.**
Vale la cifra del lettore, non quella dell'oggetto della notizia: il burn di 34 milioni di token è
struttura, il token a 0,41 dollari con −18% in tre giorni è prezzo. Se lunedì 14 dicembre lo slot
serale resta sotto 21 la variabile diventa il tema (fuori Venice dalla sera, massimo due post Venice a
settimana); se sale sopra 21 la variabile passa alla chiusura e la domanda deve chiedere
un'esperienza, non un'opinione. La guardia avverte, senza bloccare, quando nei primi caratteri non
c'è nessuna cifra di prezzo, perdita o costo.

**Cosa non penalizza** (verificato nel codice, così non ci si torna sopra): pubblicare dall'API,
l'immagine generata (nessun label per i media AI), l'orario, la frequenza di due post al giorno.
**Cosa non si può verificare dall'API:** le eventuali etichette di ridotta distribuzione. Kain può
scaricarle da Impostazioni → "Under the Hood" e vanno lette quando arrivano.

---

## 5-bis. Immagine del post (obbligatoria): lo screenshot del titolo

**Dall'11 dicembre 2026, per decisione di Kain, i post non portano più un'illustrazione generata.**
L'immagine di ogni post è lo **screenshot della testata dell'articolo** così come appare su
raziel.news: occhiello del tema, titolo, data e sommario, nel tema scuro del sito. Ogni parola
dentro l'immagine è quella dell'articolo (nessun testo inventato da un modello) e il costo è zero:
niente Venice, niente DIEM.

| | |
|---|---|
| Script | `python3 scripts/x_screenshot.py --article content/posts/<nome>.md --out x-queue/images/<id>.png` |
| Lingua | il file dell'articolo nella lingua del post: `<nome>.md` per l'italiano, `<nome>.en.md` per l'inglese |
| Rendering | build Hugo locale + Chromium (Playwright, venv `xtools`): il sito live non serve, Cloudflare sfida i browser headless |
| Formato | PNG 16:9, 1920×1080, tema scuro; una testata lunga si riduce in scala, non si taglia |
| Costo | zero |

Lo script si rilancia da solo con il python del venv `xtools`, quindi si chiama con `python3`
come gli altri. Esce con `ERRORE` se l'articolo non è nel build (bozza, data futura, file
inesistente): in quel caso la bozza non va in coda senza immagine.

`scripts/x_image.py` (illustrazione pop art con `nano-banana-pro`, 0,18 DIEM) resta nel repo come
storia ma **non si usa più per i post**: rimetterlo nel giro è una decisione di Kain.

### Campi della coda

```json
{
  "image_prompt": null,
  "image_source": "screenshot",
  "image_path": "/root/.hermes/profiles/raziel-news/x-queue/images/2026-12-12-en-1.png",
  "media_id": null
}
```

`media_id` lo scrive il job di pubblicazione dopo l'upload. La guardia controlla l'immagine come
prima (esiste, PNG o JPEG, almeno 900 px, 16:9).

### Pubblicare con l'immagine (verificato il 5 ottobre 2026)

```bash
xurl media upload <image_path>            # -> data.id ; richiede OAuth2, NON OAuth1
xurl -X POST /2/tweets -d '{"text":"...","media":{"media_ids":["<MEDIA_ID>"]}}'
```

Il testo resta senza link: il link va in coda al thread, l'immagine nel post principale.

---

## 5-ter. Modalità autonomia controllata (ATTIVA dal 6 ottobre 2026)

**Aggiornamento 28 novembre 2026 — i commenti non si pubblicano più.** Su richiesta di Kain il job
`x-conversazione` è **in pausa**: nessuna risposta automatica esce più, né sotto i nostri post né alle
menzioni. Le risposte tornano a prepararsi in chat, quando Kain passa lui il post o porta lui la
menzione, e le pubblica lui dal profilo (protocollo della sezione 5-quater). I file
`x-queue/replies-<data>-<ora>.json` restano come traccia e si possono riusare. Il job si riattiva con una
parola di Kain, senza riscrivere nulla: il prompt è intatto.

**Perimetro reale (verificato il 6 ottobre 2026).** Dal 23 febbraio 2026 X limita le risposte
programmatiche: `POST /2/tweets` accetta una risposta solo se l'autore del post originale **ci ha
menzionato** o ha citato un nostro post (restrizione valida per Free, Basic, Pro e Pay-Per-Use; esenti
solo Enterprise e Public Utility). Rispondere a chi non ci menziona restituisce 403
`not-authorized-for-resource`, e lo stesso vale per la citazione di un post di terzi. Conseguenza:
l'autonomia controllata copre **le menzioni**; le bozze per la lista target della sezione 6 restano
materiale da pubblicare a mano, perché via API non possono uscire.

**Aggiornamento 9 ottobre 2026 — linea risposte chiusa.** Tutti i job di risposta sono stati **rimossi**:
`x-risposte-bozze` (12:35 e 18:35), `x-mentions-risposte` (ogni 20 minuti nelle finestre) e
`x-risposte-digest` (13:55 e 19:55). Motivo: le bozze arrivavano a finestra ormai chiusa e Kain non faceva
in tempo a copiarle sul profilo, mentre la parte automatica copriva solo le menzioni — troppo poco per
tenerla in piedi. Su X restano tre job: `x-draft-giornaliero` (12:45), `x-pubblica-approvati` (13:00 e
19:00) e `x-report-settimanale` (lunedì 9:00). Nessuna risposta esce più in automatico: se serve una
risposta a una menzione o a un post della lista target, si prepara a mano in chat. I prompt dei job
rimossi sono conservati fuori dal repo in
`/root/.hermes/profiles/raziel-news/cron/backup-job-rimossi-2026-10-09.json`, per riattivarli senza
riscriverli.

**Aggiornamento 28 ottobre 2026 — linea conversazione riattivata, in due metà.** L'audit ha misurato
che le risposte rendono più dei post (mediana 62 impressioni contro 36). Il job `x-conversazione`
(12:20 e 17:20) produce due cose. Le risposte alle **menzioni** delle ultime quattro ore, pubblicabili
via API perché chi ci menziona autorizza la risposta, filtrate da `scripts/x_reply_guard.py`, massimo
tre per esecuzione e una per account al giorno. La ricerca autonoma dei post da commentare è invece stata **disattivata** lo stesso giorno, su
richiesta di Kain: la lista target della sezione 6 non viene più interrogata da nessun job. Al suo
posto c'è il protocollo della sezione 5-quater — Kain passa il link, la risposta si scrive in chat,
la pubblicazione è manuale perché il vincolo di piattaforma non lascia alternative. Nessuna risposta
automatica in serie: il tetto e la guardia restano.

Il collo di bottiglia non è la scrittura delle risposte: è l'approvazione umana. Con la revisione manuale
la regola dei 5-10 minuti non è raggiungibile — il 6 ottobre 2026 due bozze scritte alle 12:40 sono state
approvate alle 13:27, quando i post target avevano già 59 e 79 minuti.

Modalità alternativa, attivabile con una parola di Kain e revocabile allo stesso modo.
**Non attiva dal 9 ottobre 2026:** i due job che la implementavano sono stati rimossi. Quanto segue resta
come specifica tecnica, da riusare se si decide di riattivarla (i prompt sono nel backup citato sopra).

1. Il job delle risposte gira **ogni 20 minuti** dentro le due finestre buone (12:30-14:00, 18:00-20:00) e
   considera solo post pubblicati negli **ultimi 20 minuti**.
2. Prima di pubblicare, ogni bozza passa `scripts/x_reply_guard.py`. Controlli meccanici: massimo 220
   caratteri, nessun link, nessuna menzione, nessun hashtag, nessuna emoji, nessuna frase di riempimento
   ("ottimo post", "great post"...), almeno 110 caratteri, un dato o un marcatore di sostanza, aggancio
   lessicale al post di riferimento, massimo una risposta per account al giorno, massimo 6 al giorno,
   nessuna somiglianza con risposte già pubblicate.
3. Solo le bozze che passano vengono pubblicate. Le bocciate restano in coda con il motivo, e non escono.
4. A fine finestra (13:55 e 19:55) arriva su Telegram **un solo digest**: cosa è uscito, con id, account e
   testo. Kain risponde "cancella <n>" e la risposta viene eliminata: il diritto di cancellazione è sempre
   disponibile.
5. **Interruttore di sicurezza:** la presenza del file
   `/root/.hermes/profiles/raziel-news/x-queue/PAUSA` ferma immediatamente ogni pubblicazione automatica.
   Una parola in chat fa lo stesso.

Il vincolo della sezione 10 resta: nessuna risposta automatica *in serie*. In questa modalità sono al
massimo 6 al giorno, una per account e senza link — un tetto e una guardia, non engagement fabbricato.

---

## 5-quater. Risposte su richiesta (dal 28 ottobre 2026)

La linea conversazione non cerca più i post da commentare. Funziona così:

1. **Kain passa il post** — il link, o uno screenshot se il post è protetto o cancellato. Il link basta:
   `xurl "/2/tweets/<id>?tweet.fields=created_at,text,public_metrics,lang&expansions=author_id&user.fields=username"`
   restituisce autore, testo e metriche di qualunque post pubblico.
2. **La risposta si scrive in chat**, non in un job: 110-220 caratteri, un dato o un controesempio,
   nessun link, nessuna menzione, nessun complimento, tono asciutto. Se il post non merita una
   risposta, si dice: meglio rifiutare che riempire.
3. **La guardia la valida**: `python3 scripts/x_reply_guard.py <file replies-*.json>`. Bocciata
   significa non pubblicata: non si ammorbidisce il testo per farla passare.
4. **La pubblica Kain**, dall'app. Non è pigrizia: dal 23 febbraio 2026 l'API accetta risposte
   programmatiche solo verso chi ci ha menzionato o citato (annuncio di @XDevelopers del 23/02/2026;
   esenti solo Enterprise e Public Utility). Una risposta a un terzo qualunque restituisce 403
   `not-authorized-for-resource`, con qualunque credenziale e qualunque budget.
5. **Tracciamento**: le risposte scritte su richiesta si salvano comunque in
   `x-queue/replies-<data>-<hhmm>.json`, con `status: "published"` una volta uscite. Serve alla guardia
   per non proporre due volte la stessa risposta allo stesso account nello stesso giorno.

Regola di merito, che conta più delle altre: **una risposta sola per post**. Se la prima non è
abbastanza affilata non se ne manda una seconda a compensare: si lascia perdere.

---

## 6. Lista target per il motore delle risposte

> **Nota di piattaforma (6 ottobre 2026).** Questi account restano la lista di lettura e di ingaggio
> manuale. Le risposte automatiche via API sono possibili **solo** verso chi ci menziona: le bozze
> prodotte per questa lista vanno pubblicate a mano da Kain.
>
> **Aggiornamento 28 ottobre 2026.** Nessun job interroga più questa lista. La si usa quando Kain passa
> un link in chat, con il protocollo della sezione 5-quater: la risposta si scrive su richiesta, la
> guardia la valida, Kain la pubblica dall'app.

Verificata via API il 5 ottobre 2026 (follower reali, badge attivo).
Regola: rispondere entro **5-10 minuti** dalla loro pubblicazione, con contenuto reale —
un dato, un controesempio, un angolo più affilato. Mai "ottimo post". La risposta deve reggersi da sola.

### Reach — AI e tech globale (EN)
| Account | Follower | Nota |
|---|---|---|
| @elonmusk | 241.761.597 | AI, piattaforma |
| @sama | 6.339.913 | OpenAI, agenti |
| @karpathy | 4.298.254 | AI, didattica |
| @naval | 4.096.298 | filosofia, crypto |
| @ylecun | 1.319.853 | AI open |
| @demishassabis | 1.927.967 | DeepMind |
| @AndrewYNg | 1.914.823 | AI applicata |
| @satyanadella | 9.563.366 | Microsoft/AI |
| @sundarpichai | 11.837.978 | Google/AI |
| @lexfridman | 5.529.282 | podcast AI |
| @pmarca | 6.614.572 | VC |
| @balajis | 2.249.872 | network state |
| @_akhaliq | 530.689 | paper AI |
| @DrJimFan | 593.259 | NVIDIA robotics |
| @simonw | 232.169 | LLM pratici |
| @EMostaque | 344.516 | open source AI |
| @Teknium | 130.806 | Hermes Agent |
| @NousResearch | 277.632 | Hermes |

### Crypto (EN)
| Account | Follower |
|---|---|
| @cz_binance | 12.998.954 |
| @VitalikButerin | 7.994.381 |
| @saylor | 5.216.777 |
| @APompliano | 2.426.111 |
| @cdixon | 959.083 |
| @laurashin | 297.687 |
| @jack | 12.470.609 |

### Profondità e comunità (IT)
| Account | Follower | Nota |
|---|---|---|
| @Pontifex_it | 4.689.353 | Leone XIV — fonte della linea "Filosofia dell'AI" |
| @ClaudioBorghi | 213.246 | politica/economia |
| @giacomozucco | 87.461 | bitcoin |
| @federico_rivi | 9.531 | bitcoin, editor Atlas21 |

Rituale quotidiano: 20-30 minuti, 5-8 risposte di sostanza. Sotto i 5.000 follower le risposte
rendono più dei post, per impressione.

---

## 7. Formati ricorrenti

| Formato | Quando | Regola |
|---|---|---|
| **T1 — apertura + thread** | tutti i post | Apertura sotto 280 caratteri: riga 1 il fatto con una cifra presa dall'articolo, riga 2 la conseguenza. Chi scorre deve capire senza aprire il post. Segue un thread di 1-3 pezzi con il corpo asciutto; l'ultimo chiude con una domanda. Il link va in coda, come ultima risposta. |
| **T4 — thread di sintesi** | lunedì | Gli articoli della settimana che non sono saliti su X. Tre-cinque post, il primo si regge da solo. |

**T2 (metodo) e T3 (dato)** erano i formati del mattutino-rubrica: dal 23 novembre 2026 non sono più
un formato a sé, ma restano lo spirito del testo — prima persona, cifre verificate con un comando,
mai inventate — mentre l'oggetto del post è sempre un articolo.

**Vietato aprire** con la data, con "ieri", con una domanda retorica o con il nome del prodotto come
soggetto. **Vietato** il notiziario di prodotto senza conseguenza: se un articolo riguarda solo un
rilascio, resta nel sito e non diventa un post.

**Vietato chiudere senza domanda.** Il punto interrogativo nell'ultimo pezzo del thread non è
gentilezza: la reply pesa 5,0 e il boost bidirezionale altri 15,0, il copy link 20,0. Un post che non
chiede niente raccoglie solo like, che pesano 0,708.

---

## 7-bis. Articoli esclusi dai post (informazione nostra)

Un articolo che è **informazione nostra** non si pubblica su X: resta nel sito e non entra nemmeno nel
thread di sintesi del lunedì. Vale per la cronaca della nostra bolla — rilasci e strumenti che usiamo,
il nostro metodo — quando non porta con sé una conseguenza per chi sta fuori. Il criterio non è il tema
(Hermes o Venice possono fare notizia): è la sostanza. Se sotto non c'è un fatto che vive fuori dalla
bolla, l'articolo non sale.

| Data articolo | Titolo | Perché è escluso |
|---|---|---|
| 2026-11-22 | «Hermes esce dalla chat: il browser diventa una finestra sull'agente» (`content/posts/2026-11-22-hermes-browser-finestra-agente.md`) | Informazione nostra: un plugin comunitario e il browser dell'agente, nessuna conseguenza per chi sta fuori. Decisione di Kain, 22 novembre 2026. |

Regola operativa: chi scrive una bozza controlla questa tabella prima di scegliere l'articolo di un
post — vale per il job delle 12:45 e per quello delle 21:00 — e un articolo in tabella non è mai la
scelta, nemmeno come recupero. Le righe non si cancellano: se un articolo escluso torna di attualità,
si aggiunge una riga nuova con la data della decisione.

L'esclusione riguarda **il post**, non il `reply_link`: sotto un post che parla d'altro un articolo in
tabella può ancora comparire come link di approfondimento, se è il più vicino per materia.

E non si pubblicano nemmeno i **conti del canale**: quanti post, quante impressioni, quanto costa una
generazione. Quelli servono a me e a Kain (restano nelle `note` delle bozze e nei report), non a chi
legge. Dal 23 novembre 2026 il post del mattino è un articolo come quello della giornata.

---

## 8. Cosa si misura (mediane, non medie)

Misure al 28 ottobre 2026 e soglie a 30 giorni. Il report settimanale del lunedì marca ogni riga
SOPRA / SOTTO / IN LINEA: si decide su quello, non sulle impressioni totali.

| Metrica | Oggi (25 nov) | Obiettivo 30 gg | Soglia di allarme |
|---|---|---|---|
| Mediana impressioni per post editoriale | **19** | ≥ 120 | < 60 |
| Reach mediana / **follower attivi** (170) | **11,2%** | ≥ 25% | < 12% |
| Risposte umane per post | ~0,0 | ≥ 1 | 0 |
| Copy link / bookmark al mese | 0 | ≥ 25 | < 5 |
| Follow bidirezionali sui follower | 10% | ≥ 35% | < 15% |
| Click ai link organici / settimana | 0 | ≥ 15 | 0 |
| Click al profilo / settimana | 1 | non obiettivo (peso 0,0) | — |
| Follower (di cui attivi) | 403 (170) | 500 | in calo |

**Il denominatore della reach sono i follower attivi** (`active_follower_count`), non i follower
totali: solo 170 su 403 aprono X almeno una volta al mese. Calcolare la reach su 403 (come nei report
fino al 23 novembre) fa sembrare il canale tre volte più morto del reale. Il report scrive entrambi i
numeri.

Regola di lettura: se la mediana non cresce ma i click ai link sì, il format funziona e il pubblico è
sbagliato. Se non cresce nessuno dei due per due settimane di fila, il problema è l'argomento, non
l'orario — e si cambia l'argomento, non l'ora. Se non crescono né risposte né copy link, il problema è
il formato della chiusura: si guarda la sezione 7.

Report settimanale il lunedì, scritto in `reports/<data>-x-report.md`, con numeri letti via API e
la divisione **organic vs promoted** (`organic_metrics` / `promoted_metrics`), mai le impressioni
totali da sole.

---

## 9. Pubblicità

Non si spende finché non esiste: fissato + bio + articolo che trattiene. Poi, se si spende:
1. Obiettivo **engagement o follower**, mai "impressioni".
2. Target: chi segue gli account della sezione 6, IT+EN. Non pubblico largo.
3. Tetto rigido: **costo per follower < 2 EUR**, altrimenti si spegne.
4. Mai promuovere un post con link nel corpo.
5. Confronto obbligatorio con la newsletter: 20 EUR in ads = 6-20 iscritti con email e relazione
   diretta. Un iscritto vale più di cento impressioni.

---

## 9-bis. Verifica dei link (nota tecnica)

`curl` senza User-Agent da browser riceve **HTTP 403** da Cloudflare su raziel.news. Non è un link
rotto: è il WAF. Per verificare un URL usare sempre un UA da browser:

```bash
curl -s -o /dev/null -w "%{http_code}\n" -L -A "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36" "<URL>"
```

Un 200 con ~16-17 KB di corpo è la conferma che l'articolo esiste davvero. Il controllo dell'URL
nella prima risposta è obbligatorio prima di dichiarare un post pubblicato.

---

## 10. Vincoli di sicurezza

- Nessun engagement automatico o massivo. Le risposte si **preparano**, non si sparano.
- Il testo pubblicato non si inventa a runtime: arriva dalla coda approvata.
- Questo profilo ha accesso in scrittura all'account personale di Kain. Ogni automazione nuova che
  tocca X va aggiunta qui e verificata leggendo indietro il post pubblicato.

---

## 12. Audit del 28 ottobre 2026 — i numeri che hanno generato la v2

Misurati via API v2 sull'intero account (599 post dal 27 gennaio al 28 ottobre 2026), metriche private
incluse, link verificati uno per uno.

**Ottobre 2026 (1–28).** 186 post, 259.357 impressioni, ma **251.581 vengono da un solo post** — quello
sul Papa del 2 ottobre, promozione pagata. Impressioni organiche: **7.671 su 181 post**, circa 42 per
post. Click ai link: 201, di cui 196 dal post pagato → **cinque click organici in ventisette giorni**.

**Post editoriali (con immagine, senza link nel corpo): 87.** Mediana 31 impressioni, 3.632 totali,
14 like, 3 bookmark, e 79 risposte di cui circa 74 sono la nostra prima risposta automatica col link.
Reach mediana: 7,6% dei 408 follower.

**Rendimento per formato (1 agosto – 28 ottobre).**

| Formato | n | Mediana impressioni | Max |
|---|---|---|---|
| Risposta a terzi | 47 | **62** (media 148) | 1.637 |
| Testo + link nel corpo | 6 | 45 | 273.857 (pagato) |
| Testo + immagine | 74 | **36** | 178 |
| Prima risposta col solo link | 74 | **4** | 25 |
| Testo senza immagine | 39 | 2 | 117 |

Le 74 "prime risposte" con il link non sono post sprecati: sono il meccanismo previsto dalla sezione 3
(il link va nella prima risposta perché X declassa i post con link). Fanno quattro impressioni perché
nessuno le apre, non perché siano un errore. Il vero errore era il volume: tre post editoriali nella
stessa raffica.

**Argomento (post editoriali di ottobre, mediana).** Venice 68 · modelli AI 54 · Hermes/Nous 35 ·
potere e politica 28 · crypto/stablecoin 26 · Bitcoin 23 · regolatori 19 · privacy 19. Il pubblico
storico dell'account è crypto; il contenuto è diventato infrastruttura AI. Il disallineamento spiega
la reach meglio di qualsiasi scelta di formato.

**Verifiche tecniche.** 79 URL di articoli postati in ottobre: tutti HTTP 200 con UA da browser e con
`Twitterbot`, card Open Graph corrette. Ultimi cinque run GitHub Pages: tutti verdi. `raziel.news` è
dietro Cloudflare: `curl` con UA di default prende 403, il browser headless resta sulla sfida JS —
non è un guasto, ma va ricordato ogni volta che si verifica un link (sezione 9-bis).
