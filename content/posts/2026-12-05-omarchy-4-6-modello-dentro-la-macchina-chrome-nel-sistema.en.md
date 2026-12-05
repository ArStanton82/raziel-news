---
title: "Omarchy 4.6 puts the model inside the machine and Chrome inside the system"
date: 2026-12-05
draft: false
categories: ["Omarchy", "AI"]
tags: ["Omarchy 4.6", "TensorFold", "local models", "Tailscale", "DGX Spark", "Inkling 2 Mini", "Google Chrome", "Secure Boot", "Omacom Foundation"]
url: "/en/2026/12/omarchy-4-6-puts-the-model-inside-the-machine-and-chrome-inside-the-system/"
summary: "Release 4.6 runs agents on local models and the foundation pays for the engine that makes them fast. Meanwhile Chrome takes Chromium's place."
---

On 2 December omarchy.org announced 4.6 and put online the ISOs for x86, ARM and Snapdragon, plus the editions for China. The headline of the release says where it wants to go: "runs local models". In the agents panel, `Super + Ctrl + X`, there is now an entry "Use a local model": Omarchy reads the memory, lists only the open models that fit, marks one as recommended and launches it from that screen. On normal machines the recommended one is Inkling 2 Mini by Thinking Machines, 31 GiB in memory and 62 tokens per second; on two DGX Spark units joined by a cable, DeepSeek V4.1 Flash up to a million tokens of context. A button exposes it on the tailnet: other machines use it as if it were local.

A thousand pull requests from sixty contributors in four weeks. But the fact is not the feature: it is the money underneath.

## The engine someone has to pay for

The same day the Omacom Foundation announced it would become premier sponsor of TensorFold for three years. It is an inference engine written in Zig, with Metal and CUDA kernels written by hand, Apache-2.0 licence, a single binary. The release says it without hedging: the leap of local AI in 4.6 is built on that work, and it is the patrons who pay for it. Two days later the foundation handed out $10,000 to the winners of the plugin competition.

The structure is the same: the foundation buys the layer nobody buys, because an engine nobody maintains dies within a year. And it is proof that "local" does not mean "without suppliers": the supplier has a name, a three-year contract, a company behind it — TensorFold Labs, inside NVIDIA Inception, with an enterprise product on the price list.

## Where control moves

You do not pick the model: the catalog picks it based on RAM. Below 32 GB of a modern card there is nothing, and whoever asked for guidance on an old Maxwell was told that the official recipes skip it.

Underneath sits the layer that matters: the kernels are Metal and CUDA, that is Apple and NVIDIA. An engine that speaks only the languages of two vendors is local in the sense that the computation happens at your home, not in the sense that the substrate is neutral.

The release notes say the model runs in a closed container, without network: fair enough, but the weights are still downloaded once from a server that is not yours.

## Chrome in Chromium's place

It happens in the same release. New installs open Google Chrome instead of Chromium: faster, 32 against 25 on Speedometer, Netflix and the rest of DRM video work, account sync works. The price is named Google: Chromium is free, Chrome is not, and the difference shows on the day a useful feature stays only in the vendor's build.

## China as a dress rehearsal

The Chinese edition is not a translation. It remaps the keys that elsewhere open YouTube, X, ChatGPT and Grok onto local services, hides the unreachable ones, replaces Slack with DingTalk and Cloudflare's DNS with AliDNS, and takes packages from Chinese mirrors.

It is the dress rehearsal of how much autonomy is worth: there, "local" means depending on another infrastructure, with its own rules. Whoever sits in Italy is not in a different position, only a more comfortable one — Cloudflare above, DigitalOcean below, and the recommended models arriving from American labs.

## What changes for whoever uses the machine

The good news is worth money: an agent running on a local model has no subscription, no tokens to count and does not send out the files it works on. For whoever has 64 GB of RAM it is a real change of economics. The second piece of good news is that Secure Boot and the kernel signed by Omarchy make the machine usable where IOMMU and lockdown are needed.

Worth knowing: RAM is the new bottleneck. Secure Boot requires a trip through the BIOS and the Microsoft shim has not been submitted yet; switching the bootloader is one-way and wipes the snapshots.

## The point

Omarchy did the right thing and showed the bill. Bringing the model into the machine strips power from the API and hands it to whoever pays for the engine, whoever signs the kernel, whoever compiles the catalog and two graphics card makers. Control has not disappeared: it moved up a floor, and now it can be seen.

The question to keep open is not whether local AI is better than the cloud. It is whether in three years that engine will still be Apache-2.0 and still compilable by whoever does not have a DGX Spark under the desk. Today the written answer exists: "stays open source, stays independent". The check comes later, and the one doing it is whoever installs.

---
*Verified sources: omarchy.org/news/2026/12/omarchy-4-6/ (5/12/2026: release of 2/12 on local models, catalog by RAM, DGX Spark, Tailscale, container without network, Chrome as default, China edition); github.com/omacom/omarchy/releases (5/12/2026: v4.6.0-rc3 notes; the final 4.6.0 tag is not on GitHub yet while the 4.6.0 ISOs answer 200); omarchy.org/news/2026/12/omacom-foundation-to-be-premier-sponsor-of-tensorfold/ (5/12/2026, DHH, 2/12: three-year sponsorship, Zig, Metal and CUDA, "stays open source, stays independent"); tensorfold.dev/brief (5/12/2026: Apache-2.0, NVIDIA Inception, enterprise product); omarchy.org/news/2026/12/the-second-plugin-competition-winners/ (5/12/2026, HANCORE, 4/12: 575 voters, $10,000); omarchycentral.com (3-4/12: independent confirmation, licence and README); fosswire.org/news/omarchy-46-rc3-adds-local-and-tailnet-ai-models-systemd-boot (5/12/2026); techaeris.com/2026/12/04/omarchy-4-6-local-ai-dock-fortnite (5/12/2026: China edition details); X, @dhh timeline and "Omarchy" search (5/12/2026: Strix Halo, 4.7, recipes that skip Maxwell and 4 GB).*
