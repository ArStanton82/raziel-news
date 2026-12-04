---
title: "The Quantum Panic Sold an Algorithm That Is Not Galactic Enough"
date: 2026-12-04
draft: false
categories: ["Crypto", "AI"]
tags: ["Bitcoin", "post-quantum", "Anthropic", "Coinbase", "markets"]
summary: "Four Anthropic papers, a joint inter-agency statement and a 12% drop: but the attack they describe does not work at real sizes."
url: "/en/2026/12/the-quantum-panic-sold-an-algorithm-that-is-not-galactic-enough/"
---
On Thursday bitcoin lost as much as 12%, falling below 51 thousand dollars, its lowest level since August 2024; on Friday it was trading just above 51 thousand. The cause is a discovery about cryptography. Its scope is far narrower than what the price sold.

## What they actually published

On 30 November Anthropic published four mathematics papers on lattices, the structure behind ML-KEM and ML-DSA, two post-quantum standards chosen by NIST in 2024. The main one is titled "Galactic quasi-polynomial quantum algorithms for integral and module lattices" and was found using unreleased Claude models.

The result is real. Its scope is not. The authors write that the time bounds are asymptotic and that the algorithms "are not practical for the parameter sets of ML-KEM and ML-DSA": they are galactic, fast in theory, too slow for any real input. The independent review group, 21 cryptographers, calculates that at standardized sizes it would take "vastly more computation" than the best known attacks: not even 2^1000 quantum operations would be enough against the smallest versions. RSA and elliptic curves, the cryptography that actually protects bitcoin, stay outside these papers.

## Then the statement

On 2 December the Office of the National Cyber Director, the NSA and CISA signed a joint statement: frontier models have solved mathematical problems "previously unsolved", with "real implications" for cryptographic systems. The current assessment, made "in consultation with these companies", is that the advances "do not present an immediate and widespread threat". The invitation: update infrastructure "expeditiously", under executive order 14412 on the post-quantum transition. No algorithm is named, and Bitcoin is not mentioned.

It is a migration notice, not an alarm. The market read the second thing.

## Who was buying while others sold

On 3 December Brian Armstrong declared an internal "Code Red" at Coinbase, specifying that there is no immediate threat and that most of the bitcoin in custody has an undisclosed public key. In the same hours more than 2,300 bitcoin dormant for 17 years moved to addresses that hide it: it reduces exposure, it does not remove it.

Two purchases, meanwhile. US spot ETFs took in 190.2 million dollars on 2 December, the first inflow after ten sessions and 4.18 billion of outflows. Twenty One Capital bought 93.59 bitcoin for 5 million, at an average of 53,426 dollars.

## Buterin's criticism

Vitalik Buterin said the most useful thing, and it is not about price: it would have gone better if, instead of "vagueposting", the results had arrived "in open science fashion", or at least with the names of the algorithms involved and a measure of the risk. For Ethereum he points to a simple path: EIP-8141 and a few companion EIPs.

The distinction the market skipped: a result that lowers long-term confidence and a demonstrated break are different things, and only the second justifies a minus 12% in a day. The signal is not the crash: it is the migration clock, which now runs faster for everyone.
---
*Verified sources: CISA, ONCD and NSA, "Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities", 2 December 2026; Anthropic, four papers on lattices of 30 November 2026, title and declared limits ("not practical for the parameter sets of ML-KEM and ML-DSA") taken from Tenable, Incidenture and Crypto Briefing, 30 November-1 December 2026; Cryptography Incident Review Group, initial assessment (21 cryptographers, cost far higher than the best known attacks, note on 2^1000 operations), 30 November 2026; Cointelegraph, "Coinbase declares Code Red as quantum fears could reshape crypto investing", 3 December 2026; Bitcoin Magazine and Fortune via Yahoo Finance, Armstrong's internal memo, 3 December 2026; Cointelegraph, "Here's what happened in crypto today" (2,300 dormant bitcoin, Chainalysis analysis), 4 December 2026; Bloomberg, "Bitcoin Hovers Around Two-Year Low After AI, Quantum Panic" (Thursday's low below 51 thousand dollars, Friday's 3.7% rebound to 51,667 $), 4 December 2026; ITV News and Trading Economics (Friday's level around 51-52 thousand dollars), 4 December 2026; Farside Investors via OnchainBeat and Coinotag (190.2 million of inflows on 2 December, 4.178 billion of outflows from 17 November to 1 December), 3 December 2026; Business Wire, Twenty One Capital press release (93.59 BTC at 53,426 $, 43,935 BTC in treasury), 3 December 2026; Decrypt via LCX and Crypto Economy, Buterin's statements of 3 December 2026 on vagueposting, open science and EIP-8141/8288.*
