---
title: "Post-quantum, the House sets a deadline for banks (and four crypto groups)"
date: 2026-12-23
draft: false
categories: ["Crypto", "Blockchain"]
tags: ["post-quantum", "bitcoin", "anthropic", "claude", "regulation"]
summary: "Bipartisan letter to 48 financial organisations: migrate now. The same day Anthropic publishes 222 cryptographic notes written by Claude."
url: "/en/2026/12/post-quantum-the-house-sets-a-deadline-for-banks-and-four-crypto-groups/"
---

Four pages dated 22 December, signed by the chairs and ranking members of the House Financial Services and Intelligence committees. Addressees: 48 organisations in the financial sector, four of them crypto. The message is a deadline, not an invitation: "immediately transition to post-quantum cryptography."

## "A mission with no margin for error"

The signature is bipartisan and complete: French Hill and Maxine Waters for Financial Services, Rick Crawford and James Himes for Intelligence. The reasoning is that the speed of AI in cybersecurity and mathematics has advanced "in ways unimaginable last year", and that the threat no longer comes only from nation states but from criminal organisations able to use open-weight models. The authors cite $26.65 trillion in assets at FDIC-insured banks and thrifts as of 30 September. Among the 48 addressees are the Blockchain Association, the Crypto Council for Innovation, the Global Blockchain Business Council and The Digital Chamber; the letter recalls that Ethereum developers are aiming at post-quantum improvements in the Hegotá upgrade and Bitcoin developers at new signature schemes. For Ji Hun Kim (Crypto Council for Innovation) the migration "is only the first step": agility is needed to keep updating.

## Claude among the reviewers

The same day Anthropic published `anthropics/crypto-notes`: a repository with a single commit, "Initial release", authored 22 December at 18:15 UTC, and 222 numbered cryptographic notes. The most discussed is 000011, a 17-chapter review of a proposal for a quantum-resistant Bitcoin output that appeared on Delving Bitcoin on 7 December, signed by Antoine Poinsot and nine collaborators: P-521 signatures for everyday spending, a SHRINCS-based fallback leaf. There are 156 test vectors for verifiers, formal proofs in Lean 4, and the conclusion, picked up by the trade press, that forcing SHRINCS is "about as hard as a brute-force attack" even across 100 million keys. Anthropic did not accompany the repository with a post: the note is discussed on Delving Bitcoin, not in a press release.

## The market saw something else

Bitcoin Magazine announced bitcoin at $48,000 and then at $49,000, attributing the move to Anthropic's publication. At nine in the morning on 23 December CoinGecko quotes $47,235 (+3.7%) and DefiLlama 47,227: the level is that one, the link to the cryptographic notes is the newspaper's reading, not a demonstration.

## The blind spot

An industry that asks its clients to migrate in a hurry uses AI to work out how to do it, and at the same time has to defend itself from an AI ever better at attacking. The difference, for now, is that the defence is published on GitHub and the threat is announced with a letter.

---
*Verified sources: House letter of 22/12/2026 (financialservices.house.gov, PDF read 23/12/2026: 48 organisations in cc, four crypto, signatures Hill, Waters, Crawford, Himes); Cointelegraph, 23/12/2026 (FDIC data on $26.65 trillion in assets as of 30/9, Hegotá upgrade, CCI statements); anthropics/crypto-notes repository via GitHub API (single commit of 22/12/2026 18:15 UTC, 222 entries in the notes folder); Delving Bitcoin, thread on Anthropic's note (22/12/2026); AI Chat Daily and altcoingordon, 23/12/2026 (contents of note 000011, 156 vectors, Lean proofs); CoinGecko and coins.llama.fi APIs for the bitcoin price of 23/12/2026.*
