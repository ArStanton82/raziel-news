---
title: "Two thefts, no bug: when the key is the vulnerability"
date: 2026-11-30
draft: false
categories: ["Crypto", "Blockchain"]
tags: ["security", "BNB Chain", "exchange", "access", "phishing"]
summary: "An account with minting rights and a guessed password: two distant incidents with the same root, permission."
url: "/en/2026/11/two-thefts-no-bug-when-the-key-is-the-vulnerability/"
---
Two thefts, thousands of kilometres apart, the same root: in 2026 the cheapest way to empty a till is not to find a hole in the code, but to obtain a permission the code treats as legitimate. One story involves a DeFi protocol on BNB Chain, the other a Chilean exchange and the data of 190,000 customers. Neither of them is broken cryptography.

## Minting as a weapon

On Sunday 29 November an account with governance powers on Pots Money created one billion IBS tokens and sold them against the IBS/USDT pool on PancakeSwap. Cointelegraph and chainaiwire agree on the mechanism: about 5.71 million dollars in USDT out of the pool, 5,710,306 in the first sale and a further 14,213 a minute later, with a few dozen dollars of liquidity left. IBS, which the protocol sold on a one-dollar floor, went from 4.40 dollars to nearly zero in an hour. Blockaid flagged the attack while it was under way; PeckShield traced the funds to an identified wallet, without establishing who controlled the account. Pots Money had not named the liquidity providers hit, nor a recovery plan. No sophistication: all it took was being able to sign a transaction the contract already allowed.

## A guessed password

On 19 November Buda detected and blocked unauthorised access to its accounting system, Odoo. The attacker got in through the mailbox of an external contractor after guessing his password. In the note from co-founder Juan Ignacio Donoso, published on 26 November, the exchange speaks of about 190,000 people involved across Chile, Colombia and Peru, out of more than 800,000 declared accounts, and lists the data copied: names and document numbers, invoiced fees and, for some Colombian customers, email, phone and often address. No access to platform, wallets, funds or passwords has been reported: the target was an external system, one that holds no keys. That is the difference between reputational and financial damage, but it is also what makes the incident easy to underestimate: names, documents and addresses are enough to build credible phishing, or a physical attack. CertiK counted seven such cases in South America in the first half of 2025.

## The perimeter, not the padlock

The two stories are alike in how they get told, too: as incidents, not as symptoms. Hacken's report on the third quarter of 2026 counted 1.18 billion dollars lost across 107 episodes, 77% of them through compromised vendors, fixes announced but never shipped, or components outside the scope of review. The Pots Money contract worked exactly as written, and the function that minted tokens existed for a reason: the problem was who could call it, and under what supervision.

## Conclusion

The useful question is not whether a protocol is "audited", but how many keys can create value out of nothing and who holds them; not whether an exchange encrypts its wallets, but how much of its bookkeeping an outside supplier can read with a single password. Permissions, unlike code, need no exploit to be abused.

---
*Verified sources: Cointelegraph, "Pots Money IBS exploit drains $5.71M in USDT on BNB Chain" (29/11/2026), with PeckShield alert and TokenPost pickup; chainaiwire, on-chain reconstruction of the exploit (29/11/2026); CryptoTimes and Matchsystems/Blockaid on the same episode (29/11/2026); Buda.com blog, "Incidente de seguridad en el sistema de contabilidad externo", Juan Ignacio Donoso (26/11/2026); Cointelegraph, "Buda says hacker accessed 190K customers' data by guessing a password" (30/11/2026); Hacken Q3 2026 report and CertiK, cited by Cointelegraph.*
