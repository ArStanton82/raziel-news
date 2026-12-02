---
title: "Venice entra nel catalogo plugin di Hermes: prima la distribuzione, poi il conto"
date: 2026-12-02
draft: false
categories: ["Venice.ai", "AI"]
tags: ["Venice", "VVV", "Hermes Agent", "plugin"]
summary: "Venice diventa un modello selezionabile dentro Hermes Agent. Il plugin è nel tier community e il burn resta piccolo rispetto alle emissioni."
---

La notizia sta in una riga di terminale: `hermes plugins install venice`. Da martedì 1 dicembre Venice è un plugin del catalogo di Hermes Agent: si installa, si incolla una chiave API, i modelli si scelgono per nome. Bankless l'ha spiegato su Yahoo Tech, ma la fonte primaria è il repository `veniceai/venice-hermes-plugin` — licenza MIT, creato il 16 novembre, aggiornato il 23.

## Cosa c'è dentro, e cosa no

Il plugin legge il catalogo live: Hermes conosce context window, prezzo e supporto a tool, vision e reasoning di ogni modello. È però soltanto un model provider: chat e nient'altro. Gli endpoint di immagini, video, audio e web search restano fuori, e l'autenticazione è a chiave API, non a pagamenti wallet x402.

È un punto d'arrivo: due pull request avevano provato a portare Venice nel core, una chiusa e una ancora aperta; il plugin indipendente è passato sotto l'organizzazione di Venice a metà novembre ed è uscito come v1.0.0.

## Il tier conta più di quanto sembri

Nous ha unito la voce di catalogo il 24 novembre, ma nel tier «community», non in «official» o «verified». Venice ha chiesto di essere considerata per il tier verificato, che in Hermes sblocca la scheda di onboarding e l'installazione predefinita. Gli utenti la vedono poco e pesa molto: la distribuzione non si conquista con l'integrazione tecnica, ma con la fiducia che il catalogo attribuisce a chi la propone.

Il disclosure del plugin avverte che i prompt vanno all'API di Venice e che le richieste ai modelli «anonymized» — Claude, GPT, Gemini — sono inoltrate alle aziende che li servono. Per la riservatezza restano i modelli «private»: GLM, Qwen, DeepSeek.

## Il conto in VVV

L'altra faccia è l'economia. Su DefiLlama il TVL di Venice è zero per metodologia: lo staking è una serie separata, 827,93 milioni di dollari, il 67,78% della capitalizzazione di 1,22 miliardi. Le fee, cioè il valore in dollari dei VVV ricomprati e bruciati, valgono 1,18 milioni a novembre e 5,21 milioni cumulati. VeniceStats aggiunge la composizione: 33,98 milioni di VVV bruciati in totale, il 29,5% della supply, ma per il 99% si tratta di eventi una tantum — l'airdrop e il buyback del marzo 2025. I burn ricorrenti da novembre 2025 sono 442.010 VVV, circa il 22% delle emissioni annuali dichiarate di 2 milioni. Il prossimo ciclo è atteso per l'8 dicembre, con 18.945-25.168 VVV stimati.

## Due numeri, tenuti separati

Il plugin è una notizia di distribuzione più che di prezzo: allarga la superficie da cui arrivano acquisti di crediti, quindi burn — chi spende 100 dollari di crediti API ne brucia 5. Ma il flusso resta l'ombra on-chain del fatturato, non il fatturato: DefiLlama esclude per metodologia abbonamenti, API e DIEM. Il run-rate di 216 milioni di dollari che circola è una stima del tracker, non una disclosure della società.

Due numeri veri, tenuti separati, dicono più di uno arrotondato: un'integrazione che apre un canale, e un bruciatore che finora compensa circa un quinto delle emissioni.

---
*Fonti verificate: repository `veniceai/venice-hermes-plugin` (API GitHub, 2 dicembre); Bankless via Yahoo Tech, «Venice Joins Nous Research's Hermes Agent Plugin Catalog» (1 dicembre); DefiLlama, pagina protocollo Venice (2 dicembre: TVL 0 $, staking 827,93 mln $, fee cumulative 5,21 mln $, novembre 1,18 mln $); VeniceStats, pagina Burns (2 dicembre: 33,98 mln VVV, 29,5% della supply, 99% una tantum, 442.010 VVV ricorrenti, prossimo burn 8 dicembre).*
