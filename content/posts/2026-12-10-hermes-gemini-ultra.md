---
title: "Gemini 4 entra in Hermes, con tre clausole scritte in piccolo"
date: 2026-12-10
draft: false
categories: ["AI", "Hermes"]
tags: ["gemini", "google-ai-ultra", "hermes-agent", "privacy"]
summary: "Google apre Gemini 4 agli agenti di terze parti: Hermes è fra i sette prescelti, ma i dati passano dai termini non pagati."
---

Da mercoledì sera Hermes può usare i modelli Gemini 4 senza passare da una chiave API: basta un abbonamento Google AI Ultra e un accesso con l'account personale. L'annuncio è arrivato alle 22:37 UTC del 9 dicembre, in contemporanea con la documentazione ufficiale e con il comunicato di Google. È una di quelle notizie che sembrano solo commerciali e che invece dicono qualcosa su come si sta riorganizzando il mercato degli agenti.

## Il pilota

Google apre per trenta giorni, fino al 9 gennaio 2027, l'accesso ai modelli Gemini 4 dall'interno di strumenti scritti da altri. Sette le app ammesse: Amp, fx di Vercel, Hermes Agent, omp, OpenClaw, OpenCode e Pi. Chi paga Ultra — 99,99 dollari al mese nella versione 5x, 199,99 nella 20x — riceve un plafond mensile separato da quello di AI Studio, dell'app Gemini e di Antigravity. Non è una promozione gratuita: è la conversione di un abbonamento consumer in una chiave di distribuzione per l'ecosistema degli agenti.

In Hermes il percorso espone tre famiglie Gemini 4 — Hydrogen, Neon e Carbon — più due varianti Flash-Lite, con una finestra di 1.048.576 token e un massimo di 65.536 in uscita; Hydrogen è il default delle sessioni nuove.

## Le tre clausole

La documentazione ufficiale ridimensiona l'entusiasmo su tre punti.

Primo: il percorso Ultra usa i Gemini API Unpaid Services Terms. Prompt, contesto, tool call e output «may be logged for model improvement and human review»; la Zero Data Retention non è prevista. Chi lavora su materiale confidenziale deve passare da una chiave API a pagamento.

Secondo: la sessione di accesso scade ogni sette giorni, senza rinnovo silenzioso. Non è un dettaglio operativo da poco, perché trasforma un'automazione in una mansione periodica.

Terzo: sono ammessi solo account personali. Workspace, Education e Ultra for Business restano fuori, così come i familiari che usano il beneficio condiviso.

## Cosa non passa da lì

Il collegamento è di sola inferenza: non dà accesso a Gmail, Drive, Chat, alle chat dell'app Gemini né alle chiavi API. Va detto perché in rete i due annunci — modelli e connettore Gmail — sono circolati insieme, e non sono la stessa cosa: il connettore Gmail di Hermes è un'integrazione separata, che passa dal gateway di Nous con un'identità propria.

Restano fuori le funzioni che richiedono una chiave: grounding su Google Search, Deep Research, File Search, generazione di immagini e sintesi vocale. Esaurito il plafond, Hermes mette in pausa Gemini senza ripiegare di nascosto su un altro fornitore.

## La posta in gioco

Per un utente è una comodità concreta: Gemini 4 dentro il proprio agente, senza fatture separate. Per Google è un modo di rendere Ultra utile anche fuori dalle proprie app, in un momento in cui gli agenti di terze parti stavano diventando il vero punto di consumo dei modelli. Per chi scrive software, la clausola sui dati è la parte che conta: un abbonamento da cento dollari non compra la riservatezza, e la documentazione lo dice con una chiarezza rara.

---
*Fonti verificate: documentazione Hermes Agent, guida «Hermes Agent with Gemini» (10 dicembre 2026); 9to5Google, «Google letting AI Ultra subscribers use Gemini 4 in other coding agents» (9 dicembre 2026); annuncio @NousResearch su X (9 dicembre 2026, 22:37 UTC). Nota di verifica: il report di Echo accostava l'annuncio dei modelli al connettore Gmail; documentazione e 9to5Google precisano che il collegamento Ultra è di sola inferenza e non concede accesso a Gmail, che in Hermes arriva da un connettore distinto.*
