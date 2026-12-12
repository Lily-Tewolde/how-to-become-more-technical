<sub>Extra: Build an MCP, Part 1 of 5 · about 15 min</sub>

# How MCP works

**In this part,** you'll learn what MCP is, the pieces involved and what actually happens when Claude uses a tool.

**Quick check before you start.** If you can answer both, skim this part and jump to [Part 2](part-2-plan-your-tools.md).
1. What's the difference between a tool and a resource?
2. When would an MCP server run on your own computer, and when would it run online?

## Why this matters

Claude is great at reading and writing, but on its own it can't see your apps. It can't check your calendar, search a store or add something to a cart. MCP, short for Model Context Protocol, is the shared way apps let Claude do those things.

Before MCP, every AI app needed its own custom connection to every other app. Now you build one MCP server, and any app that supports MCP can use it, like Claude, Claude Code, Cursor or VS Code.

When you add a connector in Claude, you're adding an MCP server someone built. Once you know how they work, you can build your own.

## How it works

### The three pieces

There are three pieces in every MCP setup ([MCP docs, Architecture overview](https://modelcontextprotocol.io/docs/learn/architecture)):
1. **The host** is the AI app you're using, like Claude or Claude Code.
2. **The client** is the part inside the host that keeps a connection open to one server. The host makes one client for each server it connects to.
3. **The server** is the program that gives Claude actions it can take in another app. That's what you'll build.

### What a server can offer

A server can offer three kinds of things:
1. **Tools** are actions Claude can take, like `search_products` or `add_to_cart`. The docs call them "executable functions that AI applications can invoke to perform actions", which means code the AI app can run to get something done.
2. **Resources** are things Claude can read for context, like a file or a product list.
3. **Prompts** are ready-made templates a person can pick, like "plan my weekly groceries".

Most servers start with tools, so that's all this lesson builds.

### Where a server runs

There are two ways a host and a server talk to each other:
1. **On your computer (stdio).** The host starts your server as a program on your machine and talks to it directly. There's no internet involved, and only you can use it. This is where everyone starts.
2. **Online (Streamable HTTP).** Your server runs on the internet at a web address, so the Claude app on your phone can use it too. Anyone who finds the address can try it, so it needs a login in front of it. Part 4 covers this.

### What happens when Claude uses a tool

Say you ask Claude, "Add a dozen eggs to my Corner Basket cart."
1. **Claude asks what's on the menu.** When it connects, the client asks your server for its list of tools.
2. **Your server answers with the list.** Each tool has a name, a description of what it does and when to use it, and the inputs it needs.
3. **Claude picks a tool.** It reads your message, sees `search_products` fits, and asks your server to run it with `query: "eggs"`.
4. **Your server does the work and sends back a result.** Here, the matching products with their ids and prices.
5. **Claude keeps going.** It sees the eggs' id, calls `add_to_cart`, and tells you what it added.

Claude only ever sees the names, descriptions and results. It never sees your code. So the descriptions you write are how Claude knows what each tool is for.

<details>
<summary><strong>Go deeper (what's under the hood)</strong></summary>

Every message between the client and the server is a small piece of JSON, using a format called JSON-RPC. Listing the tools is a `tools/list` request, and running one is a `tools/call` request with the tool's name and arguments.

Each tool also has an input schema, which is a description of the inputs it takes and their types. The Python library makes this for you from your function's inputs, so you don't write JSON by hand.

The protocol has more pieces, like elicitation, where a server asks the person a question mid-task. You don't need them for a first server. The [MCP specification](https://modelcontextprotocol.io/specification/latest) has everything.
</details>

## Do it

### 1. Look at an MCP you already use

**See a real server's menu from the user's side.** In the Claude app, open your connectors. Pick one you've added, like Google Calendar, and look at its list of tools. If you use Claude Code, type `/mcp` in a session to see your servers.

You're done when you can name two tools from a connector and guess what each one does from its name.

### 2. Spot the three pieces

**Name the host, the client and the server in your own setup.** For a calendar connector in the Claude app, the host is Claude, the client is the connection Claude keeps open, and the server is the calendar's MCP server.

You're done when you can point to each piece for one connector you use.

## Quick check

<details>
<summary>1. What's the difference between a tool and a resource?</summary>

A tool is an action Claude can take, like adding to a cart. A resource is something Claude can read for context, like a product list. Tools do things. Resources give information.
</details>

<details>
<summary>2. When would a server run on your computer, and when would it run online?</summary>

On your computer (stdio) when only you need it, from an app on that computer. Online (Streamable HTTP) when you want it from anywhere, like the Claude app on your phone. Online servers need a login in front of them.
</details>

<details>
<summary>3. Claude never sees your code. So how does it know when to use a tool?</summary>

From the tool's name and description. That's why writing clear descriptions matters so much.
</details>

---

**Next: [Part 2 (Plan your tools)](part-2-plan-your-tools.md)** | [Back to the lesson](README.md)
