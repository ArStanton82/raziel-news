---
title: "Cryptography becomes a matter of state"
date: 2026-12-07
draft: false
categories: ["Crypto", "Blockchain", "AI"]
tags: ["BN254", "Ethereum", "Tornado Cash", "NSA", "Bitcoin"]
summary: "The Ethereum Foundation declares the BN254 curve unsafe, the NSA discusses restrictions on AI-assisted research, and Bitcoin bounces 10%."
url: "/en/2026/12/cryptography-becomes-a-matter-of-state/"
---

There are weeks when crypto news runs on separate tracks: a technical advisory, a rule, a price. This week they converge, and the crossing point is called cryptography. In four days the Ethereum Foundation declared unsafe a curve used by its proofs, the NSA discussed locking down AI-assisted cryptographic research, and the market answered with a bounce: the same question, asked from three sides.

## A curve that no longer holds

On Sunday, December 6, Justin Drake and Antonio Sanso signed an advisory on the foundation's blog: BN254 "must now be considered unsafe, even against classical, non-quantum attackers." It is the curve that has underpinned SNARKs on Ethereum since 2017, and with them Tornado Cash, with roughly 480 million dollars of value locked. The foundation urges users of the mixer to withdraw "calmly", one transaction per deposit, without sharing the notes and distrusting bogus recovery services. Ethereum's layer 1 is not at risk and ether in ordinary wallets requires no action: the problem concerns rollups, bridges and applications that use BN254 proofs.

Drake spoke of the end of an era. But the advisory does not stem from a new attack: according to Vitalik Buterin it rests on "whisper networks", and the estimated security had already dropped to about 78 bits, with the risk of sliding toward 60. Some cryptographers cited by Cointelegraph dispute the assumptions: the memory the attack requires, the durability of the estimate.

## The agencies enter the laboratory

The same day Reuters reported, citing two anonymous sources, that the NSA is weighing broad restrictions on cryptographic research done with AI. Three measures are on the table: security clearance for those working on sensitive cryptography, limits on the capabilities offered to commercial clients, and a right of first read on cryptanalysis findings. Google is said to have paused its research in November, Anthropic has been waiting since October. On November 30 The Information had reported OpenAI's request to its own researchers; on December 5 OpenAI and Anthropic signed a joint statement anticipating the post-quantum migration to the first half of 2027. Two days earlier the NSA had asked to move to post-quantum cryptography "as soon as possible".

## A one-off event

Buterin offered the most interesting reading: the cryptographic apocalypse will not be a succession of models ever better at breaking everything, but "a one-off event" after which a new equilibrium settles in. The algorithms found, he argues, are complicated combinations of blocks known for decades; for elliptic curves there is a parallel scale to factoring, shifted higher up. It is a hypothesis, not a reassurance.

## The market breathes

Meanwhile Bitcoin climbed back to about 48,500 dollars, up 10% in 24 hours after the weekly low of 41,034, with the week still in the red by around 20%. CoinGecko links the bounce to reassurances on the quantum front. Faced with infrastructure turning out less solid than expected, the market chose to read the transparency as good news.

---
*Verified sources: Ethereum Foundation Blog, "A security warning about the BN254 curve", 6/12/2026 (Justin Drake, Antonio Sanso); Cointelegraph, 6/12/2026 (statements by Drake and Buterin, criticism from cryptographers, Tornado Cash TVL 480 mln); DefiLlama, Tornado Cash TVL 483.6 mln $ as of 7/12/2026; Reuters via CNBC, The Block, Cointelegraph, Fortune and Investing.com, 5-7/12/2026 (NSA, measures, pauses by Google/OpenAI/Anthropic, joint statement of 5/12, PQC advisory of 2/12); CoinGecko, Coinbase and Binance for BTC (48,402 / 48,502 / 48,596 $, 7/12/2026); @VitalikButerin thread of 7/12/2026. Note: the NSA measures are deliberations reported by anonymous sources, not adopted rules; the low cited by the media ("just above 41,000") coincides with CoinGecko's 7-day low (41,034 $).*
