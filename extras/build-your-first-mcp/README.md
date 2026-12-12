# How do I build an MCP?

An MCP server is a small program that gives Claude a menu of actions it can take in another app, like searching a store or adding to a cart. In this lesson, you'll learn how MCP works, plan the actions for a made-up grocery store called Corner Basket, build it with Claude Code, connect it to Claude and make it safe to use for real.

![Level: Intermediate](https://img.shields.io/badge/Level-Intermediate-blue) ![Type: Build](https://img.shields.io/badge/Type-Build-blue) ![Time: 80 min](https://img.shields.io/badge/Time-80%20min-orange) ![Last checked: 2026-12](https://img.shields.io/badge/Last%20checked-2026--12-lightgrey)

> **TL;DR** An app like Claude (the host) connects to your MCP server and asks what it can do. Your server answers with a list of tools, each with a name, a description and the inputs it needs. Claude reads that list, picks a tool when it fits the conversation, and your server does the work. Plan a few small tools first, and split the ones that only look things up from the ones that change something. Build it in small steps with Claude Code, test it in the MCP Inspector, then connect it. Before you use it on a real account, decide what it must never do, keep your logins out of the code and lock it to yourself.

> [!TIP]
> **New to this? Let me break it down.**
> Think of Claude as a really smart new assistant who's never been to your grocery store. She can't see the shelves and she can't touch your cart. An MCP server is the store giving her a short menu: "search the shelves", "add to cart", "show the cart", "get the checkout link". Each item on the menu says what it does and what she needs to tell the store.
>
> She reads the menu, and when you say "add eggs to my order", she knows which item to use. The store does the actual work and tells her what happened. You decide what goes on the menu, and what never does, like "pay for it".

**You'll need:**
- [Lesson 2: How LLMs and agents work](../../02-how-llms-and-agents-work/), so tools and agents make sense
- [Lesson 5: Build something with an AI agent](../../05-build-with-an-ai-agent/), since you'll build this the same way, with a `CLAUDE.md` and small steps
- A Mac, Windows or Linux computer where you can open a terminal
- Git and Python 3.10 or newer installed
- A Claude subscription (Pro, Max, Team or Enterprise) or a Claude Console account, to use Claude Code
- Node.js, only if you want to try the MCP Inspector in Part 3

**What you'll learn:**
- What an MCP server is, how it connects an AI app to your other tools, and the terms product and engineering teams use for it
- How to plan a small set of tools Claude can actually use well
- How to build an MCP server with Claude Code, test it and connect it to Claude
- What I learned building a grocery MCP for my own account, and how to make yours safe

## The parts

| | Part | What you'll do | Time |
|---|---|---|---|
| [ ] | [How MCP works](part-1-how-mcp-works.md) | The words, the pieces and how a tool call happens | 15 min |
| [ ] | [Plan your tools](part-2-plan-your-tools.md) | Pick Corner Basket's tools and what they must never do | 15 min |
| [ ] | [Build it with Claude Code](part-3-build-it.md) | Build, test and connect the server, one step at a time | 25 min |
| [ ] | [Make it safe to use for real](part-4-make-it-safe.md) | What I learned building a grocery MCP for my own account | 15 min |
| [ ] | [Wrap up](part-5-wrap-up.md) | Checklist, challenge, interview questions | 10 min |

**Copy this:** [`starter-CLAUDE.md`](starter-CLAUDE.md), the spec file you'll start from.

**Stuck on the code?** A working version is in [`reference/`](reference/). Compare against it, don't copy it. The point is to see what your agent does.

**[Start Part 1 →](part-1-how-mcp-works.md)**
