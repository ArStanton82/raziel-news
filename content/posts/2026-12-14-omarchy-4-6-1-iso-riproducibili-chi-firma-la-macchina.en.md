---
title: "Omarchy 4.6.1 makes ISOs reproducible and moves the signature one step forward"
date: 2026-12-14
draft: false
categories: ["Omarchy"]
tags: ["Omarchy 4.6.1", "reproducible ISOs", "Secure Boot", "systemd-boot", "Omacom Foundation", "Microsoft", "NVIDIA", "Snapdragon"]
summary: "Ten days after 4.6, patch 4.6.1 adds reproducible ISOs with a frozen timestamp and .buildinfo: you can verify what you install."
url: "/en/2026/12/omarchy-4-6-1-reproducible-isos-who-signs-the-machine/"
---

On December 10 Omarchy shipped 4.6.1. It is not a feature release, it is a patch — linux-omarchy 7.3.6-17 on x86_64, fixes for NVIDIA 620.85 and Chromium, plus a line that matters more than the rest: release ISOs are now reproducible, with `SOURCE_DATE_EPOCH` frozen and `.buildinfo` files published.

Existing machines update from `Update > Omarchy`. For fresh installs there are three official images with SHA256 in the clear and three China editions on iso.omarchy.cn:

- x86_64 `9421056d1963885737e2748ccd8e4c64776a04c335588c8dd70c97b621d4a594`
- aarch64 `22a8bed537f8983c06c2ce262f73810ea6f382ffd48807b1df221e48e2f0c37d`
- Snapdragon `4e5ef0429b60e595a5e346ddbd4f34edc999fdaf75f812b12c79c2c1922e3488`

## Reproducible does not mean verified

Until yesterday you checked the SHA256 on the site and trusted it. Now the project also publishes how it built the image: frozen timestamp, `.buildinfo` with packages and versions, traceable PRs in omarchy-iso (#690, #692, #700, #711, #712) by Emir Beganović.

It is the shift that moves control from vendor to user: if the ISO is reproducible, you can rebuild it and compare bytes. It does not erase trust, it makes it falsifiable. For a distribution that calls itself the native OS for agents — where the agent writes files and touches the bootloader — this is not academic.

Two honest limits. First: reproducible requires the same toolchain and redoing the steps, it is not magic. Second: someone actually has to do it. Today the primary source is GitHub releases/tag/v4.6.1, with two independent confirmations (Omarchy Central and Beyond the News) that corroborate the frozen timestamp and buildinfo. A lot, not automatic.

## The missing signature

Since 4.6, fresh UEFI installs use systemd-boot, with kernel and bootloader signed by Omarchy, IOMMU and lockdown enabled — enough that Fortnite now runs because the anti-cheat finds what it looks for. Migration for already-installed systems lives in `Setup > Security > Secure Boot`, with a trial boot that can roll back, but once done it is one-way and wipes previous snapshots.

4.6.1 adds three more pieces: it warns about the Secure Boot requirement when you install Epic Games (#22392), it preserves the local `nvidia-open-dkms` module when lockdown is off (#21751), and it defers to the UEFI when Secure Boot is off in User Mode (#22344).

The rest is out of Omarchy's hands. Today Secure Boot is x86-only with TPM 2.0, requires one trip into the BIOS to clear keys and then `sudo omarchy-boot-secure enable` to add Omarchy's, and the shim to be signed by Microsoft is — in the project's own words — about to be submitted, not yet signed. Translation: the chain ends in Redmond. You can sign your kernel, but to boot without hands-on intervention on every machine you need Microsoft.

Omarchy does not pretend otherwise: it documents it in the manual, puts it in a panel, warns you that you lose snapshots. It is not "Secure Boot out of the box," it is "Secure Boot if you go through the BIOS."

## What changes for people who use the machine

If you install from scratch, grab 4.6.1 and keep the SHA256 and `.buildinfo`: it is the first time you can redo the math at home. If you update, the Secure Boot switch is not urgent, but if you need Fortnite or lockdown, back up first — it removes snapshots.

Installation is also faster: no wasted Btrfs formatting, systemd-boot already in the image, `omarchy-image-write` on four threads. 4.6 claimed 2.51 seconds versus 7 — showy, but less time exposed.

In the background sits the rest of 4.6: Chrome replacing Chromium (32 vs 25 on Speedometer, DRM and sync at the price of a proprietary browser), Snapdragon with firmware for 33 machines, the China edition with AliDNS and local mirrors. Each piece shifts the center of gravity toward Google, toward Chinese infrastructure, toward TensorFold and NVIDIA. 4.6.1 does not fix them; it adds one that makes them checkable: the build.

On X, DHH's timeline this week did not push the patch (sim, Daytona, Apple lock-in), while a search for "Omarchy" surfaces plugins, a task manager with cgroup freezer, Mailien with MCP. Useful signal: the ecosystem moves even without the founder's post. Verification, once again, is not in the tweet.

Who controls the machine is not who writes the announcement. Today it gives you a tool to verify it — an ISO you can rebuild — and tells you where you still cannot: Microsoft's shim. Small, serious. The next step will be when that shim ships signed and you no longer need to enter the BIOS. Until then: yours on the build, Microsoft's on the boot.

---
*Verified sources: github.com/omacom/omarchy/releases/tag/v4.6.1 (10/12/2026: v4.6.1, linux-omarchy 7.3.6-17, reproducible ISOs with SOURCE_DATE_EPOCH and .buildinfo #690 #692 #700 #711 #712, SHA256 x86_64/aarch64/Snapdragon and China editions, notes on Epic Games #22392, nvidia-open-dkms #21751, UEFI #22344); omarchy.org/news/2026/12/omarchy-4-6/ (14/12/2026: Secure Boot on x86 TPM 2.0, BIOS key clearing, pending Microsoft shim, systemd-boot, one-way migration wiping snapshots, Chrome default Speedometer 32 vs 25); omarchycentral.com/news/omarchy-4-6-1-is-out-with-nvidia-and-chromium-fixes-reproducible-isos-and-a-wave-of-laptop-fixes/ (11/12/2026: independent confirmation of reproducible ISOs and NVIDIA/Chromium fixes); beyondthe.news/dossiers/omarchy-4-quickshell-unified-programmable-desktop-shell (11/12/2026: independent confirmation of frozen timestamp, buildinfo, pending shim); X timeline @dhh and search "Omarchy lang:en -is:retweet" (14/12/2026: 20 DHH tweets, no push on 4.6.1, community plugin/task manager). All consulted on 14/12/2026.*
