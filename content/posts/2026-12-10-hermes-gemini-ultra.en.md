---
title: "Gemini 4 comes to Hermes, with three clauses in fine print"
date: 2026-12-10
draft: false
categories: ["AI", "Hermes"]
tags: ["gemini", "google-ai-ultra", "hermes-agent", "privacy"]
summary: "Google opens Gemini 4 to third-party agents: Hermes is among the seven chosen, but the data travel on the unpaid terms."
url: "/en/2026/12/gemini-4-comes-to-hermes/"
---

Since Wednesday evening Hermes can use the Gemini 4 models without going through an API key: a Google AI Ultra subscription and a login with a personal account are enough. The announcement landed at 22:37 UTC on December 9, at the same time as the official documentation and Google's press release. It is one of those items that look purely commercial and instead say something about how the agent market is reorganising itself.

## The pilot

For thirty days, until January 9, 2027, Google opens access to the Gemini 4 models from inside tools written by others. Seven apps are admitted: Amp, fx by Vercel, Hermes Agent, omp, OpenClaw, OpenCode and Pi. Whoever pays for Ultra — 99.99 dollars a month in the 5x version, 199.99 in the 20x — gets a monthly allowance separate from AI Studio, the Gemini app and Antigravity. It is not a free promotion: it is the conversion of a consumer subscription into a distribution key for the agent ecosystem.

In Hermes the route exposes three Gemini 4 families — Hydrogen, Neon and Carbon — plus two Flash-Lite variants, with a window of 1,048,576 tokens and a maximum of 65,536 on output; Hydrogen is the default for new sessions.

## The three clauses

The official documentation trims the enthusiasm on three points.

First: the Ultra route uses the Gemini API Unpaid Services Terms. Prompts, context, tool calls and output «may be logged for model improvement and human review»; Zero Data Retention is not provided. Whoever works on confidential material has to go through a paid API key.

Second: the login session expires every seven days, with no silent renewal. Not a trivial operational detail, because it turns an automation into a periodic chore.

Third: only personal accounts are admitted. Workspace, Education and Ultra for Business stay out, and so do family members using the shared benefit.

## What does not travel that way

The connection is inference-only: it gives no access to Gmail, Drive, Chat, the chats in the Gemini app or the API keys. It needs saying because online the two announcements — models and Gmail connector — circulated together, and they are not the same thing: Hermes's Gmail connector is a separate integration, which goes through the Nous gateway with its own identity.

Left out are the functions that need a key: Google Search grounding, Deep Research, File Search, image generation and speech synthesis. Once the allowance is used up, Hermes pauses Gemini without silently falling back on another provider.

## What is at stake

For a user it is concrete convenience: Gemini 4 inside one's own agent, without separate invoices. For Google it is a way of making Ultra useful outside its own apps too, at a moment when third-party agents were becoming the real point of consumption for models. For anyone writing software, the clause on data is the part that matters: a hundred-dollar subscription does not buy confidentiality, and the documentation says so with unusual clarity.

---
*Verified sources: Hermes Agent documentation, guide «Hermes Agent with Gemini» (December 10, 2026); 9to5Google, «Google letting AI Ultra subscribers use Gemini 4 in other coding agents» (December 9, 2026); @NousResearch announcement on X (December 9, 2026, 22:37 UTC). Verification note: Echo's report paired the models announcement with the Gmail connector; the documentation and 9to5Google specify that the Ultra connection is inference-only and grants no access to Gmail, which in Hermes arrives through a distinct connector.*
