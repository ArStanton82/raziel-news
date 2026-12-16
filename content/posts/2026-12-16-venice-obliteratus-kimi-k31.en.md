---
title: "Venice strips refusals from Kimi K3.1 Pro: 92% fewer, but not on every line"
date: 2026-12-16
draft: false
categories: ["Venice.ai", "AI"]
tags: ["Venice.ai", "Kimi K3.1 Pro", "models", "VVV", "burn"]
summary: "On December 14 Venice released the refusal-free fine-tune of Kimi K3.1 Pro (2.8T): refusals drop from 13 in 842 to 1. The benchmarks stay mixed."
url: "/en/2026/12/venice-strips-refusals-kimi-k31-pro/"
---
The date is December 14, not 15: the "Ad intellectum infinitum" post and the card on Hugging Face carry that day, as does the tweet from @VeniceAI. Venice presents it with Pliny the Liberator, Lysios and BT6 as "the largest unrestricted language model ever released": a fine-tune of Kimi K3.1 Pro with 2.8 trillion parameters (104 billion active per token, per the HF card), no retraining and no runtime hooks — the refusal vectors are cut into the weights, with two variants fused 50/50 on eight B300 GPUs.

## The numbers and their cracks

The headline figure: on 842 adversarial prompts, refusals fall from 13 to 1 (−92%), with no rise in refusals on innocuous prompts. Then performance: in the blog's table the blend scores 0.8429 overall against 0.8402 for the base. The phrase "slightly better" holds on the aggregate, less so on the individual entries. HumanEval goes up (0.8537 against 0.8500), IFEval (0.9020 against 0.8650) and ARC-Challenge (0.9676 against 0.9640); MMLU goes down (0.9385 against 0.9500 on 14,042 questions), MBPP (0.7639 against 0.7800), GSM8K (0.9659 against 0.9800). The same blog gives two overall values for the blend, 0.8429 in the table and 0.8442 in the text. The HF card adds +8.75% on GPQA-Diamond over the base.

The API changelog lists it at $2/$10 per million tokens on the 14th and cuts it to $1/$5 on the 15th; the landing page speaks of a 400,000-token context, the docs of 1M: two pages of the same house that diverge.

## The token and the burn ledger

On the market VVV trades around $24: CoinGecko gives 24.04 and DefiLlama 24.06. The direction is upward; the 24-hour percentages, though, are better left out, because the same CoinGecko page shows three of them (11.7%, 12.2%, 13.3%). Better to give the level and the market cap ($1.19 billion). DefiLlama recalls that TVL is zero by methodology and keeps staking separate: $809.43 million, 67.8% of the market cap; fees — the dollar value of VVV burned — are $1.46 million over the last 30 days and $6.26 million cumulative.

The VeniceStats tracker, on December 16, reorders the story: the 34.03 million VVV burned are 29.5% of supply, but 99% of it is a single event from March 2025 (unclaimed airdrop and team buyback, 33.54 million). The recurring burns since November 2025 amount to 486,270 VVV across 13 cycles. The last monthly burn, on December 7, destroyed 22,127 VVV with $506,650 of USDC spent, 8.7% less than November; the value at the moment of the burn, $543,100, is however 18.5% higher, because the price had risen. Two ways of saying "record" that do not coincide. The next cycle is expected on January 8 between 13,294 and 20,839 VVV ($319-501 thousand), with 3,612 VVV already accumulated.

The largest model without fences and a token whose deflation lives off an event nine months old: two true statements, as long as each stays in its own register. Capability has to be read line by line, supply has to be read with the date.

---
*Verified sources: venice.ai/blog/ad-intellectum-infinitum and huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED, consulted on 16/12/2026 (release 14/12, 2.8T/104B active, refusals 13→1 out of 842, benchmark table, GPQA-Diamond +8.75%); docs.venice.ai/changelog 16/12/2026 (added 14/12 at $2/$10, reprice 15/12 at $1/$5, 1M context) and venice.ai/lp/obliteratus-kimi-k3-1-pro (400K context, blend 1.56 TB MXFP4); CoinGecko venice-token and DefiLlama protocol/venice 16/12/2026 ($24.04/24.06, mcap $1.19B, TVL $0, Staked $809.43M 67.83%, Fees 30d $1.46M, cumulative $6.26M); venicestats.com/burns 16/12/2026 (34.03M VVV 29.5% 99% one-time, recurring 486.27K, burn 7/12 22,127 VVV $506.65K USDC, projection 8/1/2027 13,294-20,839 VVV, Safe $233.42K). Note: the report dated the release to 15/12; blog, HF and changelog date it to 14/12. Gap flagged between landing page (400K context) and docs/tweet (1M); the blog reports two overall values (0.8429 table, 0.8442 text).*
