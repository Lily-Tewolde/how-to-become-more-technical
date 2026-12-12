<sub>Extra: Build an MCP, Part 2 of 5 · about 15 min</sub>

# Plan your tools

**In this part,** you'll pick the tools for Corner Basket, a made-up grocery store, write descriptions Claude can use, and decide what the server must never do.

**Quick check before you start.** If you can answer both, skim this part and jump to [Part 3](part-3-build-it.md).
1. Why would you split "look things up" tools from "change something" tools?
2. What makes a tool description good?

## Why this matters

When I built a grocery MCP for my own account, the hardest part wasn't the code. It was deciding what Claude should be allowed to do. Claude will use whatever's on the menu, so the menu is where you make it useful and where you keep it safe.

A few small, clear tools work better than lots of overlapping ones. Claude has to pick the right tool from a description, so every extra tool is one more chance to pick the wrong one.

## How it works

### Start from what a person would ask

Write down three or four things you'd actually say to Claude about the app. For a grocery store:
- "Do they have oat milk?"
- "Add two dozen eggs."
- "What's in my cart and how much is it?"
- "I'm ready to check out."

Each one points to a tool. That's how I got Corner Basket's four:

| Tool | What it does | Looks up or changes? |
|---|---|---|
| `search_products` | Finds products by name and returns each one's id, price and stock | Looks up |
| `add_to_cart` | Adds a product to the cart by its id | Changes |
| `view_cart` | Shows what's in the cart and the total | Looks up |
| `get_checkout_link` | Gives you a link to finish checkout yourself | Looks up |

### Split looking up from changing

A tool that only reads, like `search_products`, can run as often as Claude wants and nothing bad happens. A tool that changes something, like `add_to_cart`, deserves more care.

MCP lets you label each tool with hints, like `readOnlyHint` for tools that only look things up. Apps like Claude can use those hints to decide when to ask you before a tool runs. Label every tool honestly.

### Decide what it must never do

This is the most important line in your plan. For my grocery MCP, it was simple: **it never pays.** It fills the cart and gives me a checkout link, and I pay myself, in the store's app.

So Corner Basket has no "place order" tool at all. If a tool doesn't exist, Claude can't call it by mistake. That's stronger than a rule in a prompt.

### Write descriptions for Claude, not for you

Claude reads the description to decide when to use a tool, so write it like you're explaining it to a new assistant:
- **Say what it does and what it needs.** "Add a product to the cart, using the id from search_products."
- **Say the limits.** "Quantity is between 1 and 10. Out-of-stock products can't be added."
- **Return only what Claude needs.** A real store's search sends back huge blobs of data. Pick the few fields that matter, like name, price and stock. Smaller results mean fewer mistakes and faster answers.

<details>
<summary><strong>Go deeper (when one tool should be two)</strong></summary>

If a tool's description needs the word "or", it might be two tools. "Add or remove items" is clearer as `add_to_cart` and `remove_from_cart`, because each description can say exactly what happens.

Errors are part of the design too. When something goes wrong, return a plain message Claude can act on, like "No product with id p99. Search first to get the id." Claude reads that and fixes it on its own. A stack trace just confuses it.

Anthropic's [Writing effective tools for AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents) goes much further on naming, descriptions and what to return.
</details>

## Do it

### 1. Write your three or four asks

**Pick the app and write what you'd say to Claude.** Use Corner Basket if you're following along, or pick something you use. Keep it to four asks or fewer.

You're done when each ask fits in one short sentence.

### 2. Turn each ask into a tool

**Give each one a name and a one-line description.** Use a verb and a noun, like `search_products` or `view_cart`. Mark each one "looks up" or "changes".

You're done when you have a small table like the one above.

### 3. Write your "never" line

**Decide the one thing your server must never do, and leave that tool out.** For a store, it's paying. For an email app, it might be sending without you seeing the draft.

You're done when you can say it in one sentence, and no tool in your table can do it.

## Quick check

<details>
<summary>1. Why split "look things up" tools from "change something" tools?</summary>

Looking things up is safe to repeat. Changing something isn't. Splitting them lets you label each one honestly, so apps can ask you before the changing ones run.
</details>

<details>
<summary>2. What's the safest way to make sure Claude never pays for something?</summary>

Don't build a tool that pays. A tool that doesn't exist can't be called by mistake.
</details>

<details>
<summary>3. Why return only a few fields instead of everything the store sends back?</summary>

Claude has to read every result. Smaller results are faster, cheaper and leave less room for it to grab the wrong detail.
</details>

---

**Next: [Part 3 (Build it with Claude Code)](part-3-build-it.md)** | [Back to the extra](README.md)
