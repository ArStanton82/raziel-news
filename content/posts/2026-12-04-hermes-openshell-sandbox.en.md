---
title: "Hermes Learns to Shut Itself in a Box, and the Keys Stay Outside"
date: 2026-12-04
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "OpenShell", "sandbox", "NVIDIA", "plugin"]
summary: "The OpenShell plugin puts a Hermes profile inside an NVIDIA sandbox: folders and sites granted one at a time, API keys outside."
url: "/en/2026/12/hermes-learns-to-shut-itself-in-a-box-and-the-keys-stay-outside/"
---
An agent that can read the disk and call any site is convenient until it gets something wrong. Nous Research's answer is not a stricter prompt: it is a boundary imposed by the operating system. It is called OpenShell, it is an official plugin of the Hermes catalogue at version 0.1.0, and it is in beta.

## A box with the permissions written on the outside

The plugin runs a Hermes profile's backend inside an NVIDIA OpenShell sandbox. Chat, tools and the profile's terminal go inside; API keys and access tokens stay outside, and the sandbox never sees them: it holds only placeholders, and the OpenShell proxy inserts the real key only when the request is addressed to that key's destination. Folders and sites that were not granted are refused; during a chat the refusal opens a panel with three choices: Allow, Always allow, Deny.

Isolation changes with the platform: Microsoft MXC process containers on Windows 11, Docker on Linux. It is the difference between an agent that promises to behave and one that cannot do otherwise.

## The moment it shuts down

The most interesting detail is not the start-up but the shutdown. When the sandbox is deactivated, the page lists the cron jobs, scripts and hooks modified inside it, and asks whether to keep them or revert them. It is an accounting, not a button: the agent worked in a separate environment, and whoever let it should be able to see what it left behind.

## Beta, with a missing macOS

The limits are declared and not small. It requires Hermes v0.23.6 or higher, a profile other than the default one, and a model with at least 64K context tokens. Support covers Windows 11 24H2 or later, with the September 2026 update, and Linux with Docker and a systemd session; macOS is not supported, and the page says so without hedging. The announcement post on X listed Windows 11, macOS and Linux instead: a discrepancy in the communication, not in the documented code.

## The context of the release

OpenShell arrives a few days after v0.23.6, published on 1 December (tag on the 2nd at 05:35 UTC): 586 pull requests, 2,533 non-merge commits, 4,998 files touched and 974 issues closed. In the same release Feishu/Lark, QQ Bot, DingTalk and Weixin leave the core and become plugins, while the memory providers ByteRover and RetainDB are removed.

Read together, the two moves go in the same direction: the core gets lighter, the surface gets wider, and the perimeter around the agent becomes the real product. A modular architecture needs a credible frontier, otherwise every plugin is an open door. OpenShell is that frontier, for now on two systems out of three.
---
*Verified sources: catalogue page hermes-agent.nousresearch.com/marketplace/openshell (v0.1.0, beta, requirements, platforms, proxy behaviour, refusal panel, review at shutdown), read on 4 December 2026; README of the NousResearch/hermes-nvidia repository, main branch; GitHub release v0.23.6 of NousResearch/hermes-agent (586 PRs, 2,533 commits, 4,998 files, 974 issues, channel plugins out of the core, removal of ByteRover and RetainDB), tagged 2 December 2026; @NousResearch post of 3 December 2026 (platform list including macOS) and the CTO's presentation at the NVIDIA Developer Community livestream at GTC DC.*
