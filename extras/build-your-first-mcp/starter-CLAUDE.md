# Corner Basket MCP server

<!-- Starter CLAUDE.md from the "How to build an MCP" lesson in how-to-become-more-technical.
     Copy this into the root of your project and rename it to CLAUDE.md.
     Claude Code reads it at the start of every session.
     Change anything in it to match what you're building. -->

## What we're building

A small MCP server for Corner Basket, a made-up grocery store, so Claude can search products, add them to a cart, see the cart and get a checkout link. It runs on my computer (stdio) and uses the official MCP Python SDK.

## Done looks like

- `search_products(query)` returns each match's id, name, price and whether it's in stock, and nothing else
- `add_to_cart(product_id, quantity)` adds an in-stock product, with quantity between 1 and 10
- `view_cart()` shows each item, its quantity, its line total and the cart total
- `get_checkout_link()` returns a link and says nothing has been charged
- Every mistake returns a plain message Claude can act on, never a stack trace
- `python -m pytest` passes
- The MCP Inspector lists all four tools and each one works

## Files

- `products.json` holds the store's products. I own this file. Never edit it.
- `server.py` is the MCP server.
- `test_server.py` holds the tests.

## Rules

- It never pays. There is no tool that places an order or takes payment, and you don't add one.
- Every tool has an honest `readOnlyHint`. Tools that only look things up are read-only.
- Every tool has a description written for Claude: what it does, what it needs and its limits.
- Python 3.10 or newer. Use the standard library plus `mcp[cli]` and `pytest` only. Ask before adding anything else.
- Keep it small. One server file and one test file. No database, web server or extra files unless I ask.

## How to check your work

- Tests: `python -m pytest`
- Inspector: `npx @modelcontextprotocol/inspector python server.py`
- When you say something works, show me the command you ran and its output.

## How we work

- Tell me your plan before you write code. Then do one step at a time and stop after each step so I can check it.
- Commit only after I say a step looks good. One commit per step, with a short message that starts with a verb.
- Don't push, merge or open pull requests. I do that.
- If something here is unclear or missing, stop and ask. Mark it OPEN QUESTION rather than guessing.
