---
title: "Hermes rents the model and keeps the loop"
date: 2026-12-08
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "plugin", "claude", "gemini", "agents"]
summary: "An official plugin runs Hermes on a Claude Pro/Max subscription; the same pattern applies to Google. The agent's loop stays in-house."
url: "/en/2026/12/hermes-rents-the-model-keeps-the-loop/"
---

For years the one question separating a useful agent from a surprising invoice has been: do you have an API key? Hermes is trying to take it out of the picture. Not by buying models, but by renting the subscription the user already pays for.

## The plugin that drives Claude Code

In the official plugin repository, `NousResearch/hermes-official-plugins`, there is a directory called `claude-subscription-directsdk`, labeled without hedging "Experimental". The README explains what it does: it drives the official, unmodified Claude Code executable as a "request-scoped" model client for a Claude Pro or Max subscription. Hermes keeps its own loop, its own tools, its own approvals and context compaction; the plugin declares `kind: model-provider`, so it is not a wrapper around somebody else's product but an interchangeable model provider.

The conditions are explicit: Hermes 0.21.4 or later, Python 3.10, the Claude Code CLI installed and already authenticated. The plugin holds no credentials of its own, and each model requires a different minimum CLI version. The old dedicated repository is archived and its history has been absorbed into this directory: maintenance is what separates a piece of infrastructure from an abandoned experiment.

## The same pattern, for Google

The `google` plugin follows the same logic on the opposite side of the market: two roads, sign-in with a personal account on the AI Ultra plan — "Sign in with Google (AI Ultra)", with a monthly bonus allowance on Gemini models — or an ordinary API key. On Hermes 0.23.6, the latest stable release, published on December 2, the plugin is installed automatically.

One discrepancy is worth flagging: this morning's post announcing that "Google connects to Hermes in a few clicks" lists Gmail, Calendar, Drive, Docs, Slides and Tasks. None of that appears in the plugin README: the plugin is a Gemini model provider. Whoever reads "Google" thinks Workspace; the code says models. The difference is not a detail, because it changes what gets connected to what.

## Why it matters more than a command

The architecture is the news. If the model becomes a replaceable client, the agent's value shifts to what remains: the loop, the memory, the permissions, the way decisions get approved. It is an idea of sovereignty cut in half, and interesting for exactly that reason: the model is rented, the scaffolding is in-house.

The price of convenience is dependence on somebody else's terms, on the versions of a CLI, and on the possibility that the provider changes its mind. In the same hours Nous chose an explicit positioning: Grok Bot is perfectly fine for anyone looking for a simple tool that works the way Elon Musk wants it to, while everyone else has Hermes Agent. Meanwhile the company promises a new interface and a new installer "tomorrow", with the mobile app's code released only after publication on the stores. Nothing has shipped yet: the latest stable is still 0.23.6.

The question, at this point, is no longer which model to use. It is who owns the loop.

---
*Verified sources: README of `claude-subscription-directsdk` in the NousResearch/hermes-official-plugins repo (read on December 8, 2026); README of the `google` plugin in the same repo (December 8, 2026); GitHub API, releases of NousResearch/hermes-agent, latest stable v0.23.6 dated December 2, 2026; posts by @HermesWatcher, @NousResearch and @Teknium of December 7-8, 2026, cited as statements and compared with the code. Note: the post's list of Workspace services is not borne out by the google plugin README, which is a Gemini model provider; the marketplace announcement was unreachable during this run.*
