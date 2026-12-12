<sub>Extra: Build an MCP, Part 3 of 5 · about 25 min</sub>

# Build it with Claude Code

**In this part,** you'll set up the project, have Claude Code build the Corner Basket server one tool at a time, test it in the MCP Inspector and connect it to Claude.

**Quick check before you start.** If you can answer both, skim this part and jump to [Part 4](part-4-make-it-safe.md).
1. How does a host like Claude Code know how to start your server?
2. Why test in the MCP Inspector before connecting to Claude?

## Why this matters

You build an MCP server the same way you built the salon assistant in [Lesson 5](../../05-build-with-an-ai-agent/): a short `CLAUDE.md`, a plan, then one small step at a time. The difference is what you check. Here you're checking that each tool does what its description says, because that description is all Claude gets.

## How it works

The official MCP Python SDK does the protocol work for you. You write normal Python functions, and one line above each function turns it into a tool:

```python
from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

mcp = MCPServer("corner-basket")

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True))
def search_products(query: str) -> list[dict]:
    """Search Corner Basket's products by name, like "eggs" or "pasta"."""
    ...

if __name__ == "__main__":
    mcp.run()
```

The function name becomes the tool's name. The docstring becomes its description. Its inputs become what the AI app has to fill in. `mcp.run()` starts the server on stdio, so a host can start it on your computer.

## Do it (step by step)

### 1. Set up the project

**Make a folder, a virtual environment and a git repo.** In your terminal:

```bash
mkdir corner-basket-mcp && cd corner-basket-mcp
git init
python3 -m venv .venv
source .venv/bin/activate
pip install "mcp[cli]" pytest
```

On Windows, activate it with `.venv\Scripts\Activate.ps1` instead.

Then add two files:
- **`products.json`**: copy it from [`reference/products.json`](reference/products.json). It's the store's shelves, ten made-up products.
- **`CLAUDE.md`**: copy [`starter-CLAUDE.md`](starter-CLAUDE.md), rename it and read every line.

Add a `.gitignore` with `.venv` and `__pycache__` in it, then commit.

You're done when `git log --oneline` shows your first commit, and `git status` doesn't list `.venv`.

### 2. Ask for the plan

**Start Claude Code and ask for a plan before any code.** Run `claude` in the folder and paste:

```text
Read CLAUDE.md and products.json. Tell me your plan for building server.py
one tool at a time, with a test for each tool. Don't write any code yet.
```

Read the plan. Check it builds four tools, has no tool that pays and adds a test for each one. If anything's off, say so before it starts.

You're done when the plan matches `CLAUDE.md`, and you've said go.

### 3. Build one tool at a time

**Give it one tool, check it, commit, then the next.** Start with the read-only one:

```text
Build search_products and its tests only. Then run python -m pytest and
show me the output. Stop there.
```

After each tool:
1. **Read the diff.** Is the description written for Claude? Is the `readOnlyHint` honest?
2. **Run the tests yourself:** `python -m pytest`.
3. **Commit** once it looks right.

Then do `add_to_cart`, `view_cart` and `get_checkout_link`, the same way.

You're done when all four tools are built, `python -m pytest` passes in your own terminal and you have one commit per tool.

### 4. Test it in the MCP Inspector

**Use the Inspector to see your server the way Claude will.** It needs Node.js 22.19 or newer. With your virtual environment on:

```bash
npx @modelcontextprotocol/inspector python server.py
```

It opens in your browser. Connect, open **Tools** and list them. Then try each one:
1. Search for `milk` and check you only get the fields you planned.
2. Add `p3`, the spinach. It's out of stock, so you should get a plain error, not a crash.
3. Add something in stock, then view the cart and check the total.

You're done when all four tools show up with your descriptions, and each one does what its description says.

<details>
<summary>Stuck?</summary>

- **"Connection failed".** Check your virtual environment is on, then run `python server.py` by itself. If it prints an error, fix that first. If it just waits quietly, it's working, and you can press Ctrl+C.
- **No Node.js.** Skip the Inspector and go to step 5. Claude Code's `/mcp` shows your tools too.
</details>

### 5. Connect it to Claude

**Tell Claude Code how to start your server.** Claude needs the full path to your Python and your server file. In the project folder, with the virtual environment on:

```bash
claude mcp add corner-basket -- "$(which python)" "$(pwd)/server.py"
```

Start a new `claude` session and type `/mcp`. You should see `corner-basket` connected. Then ask:

```text
Do they have eggs at Corner Basket? Add a dozen to my cart, then show me the cart.
```

Watch it call `search_products`, then `add_to_cart`, then `view_cart`. Then ask it to "go ahead and pay". It can't, because there's no tool for it, and it should give you the checkout link instead.

You're done when Claude has used your tools to fill a cart, and couldn't pay for it.

<details>
<summary><strong>Go deeper (connecting it to the Claude desktop app)</strong></summary>

The Claude desktop app reads local servers from a file called `claude_desktop_config.json`. Open it from the Claude menu in your menu bar: **Settings, Developer, Edit Config** ([MCP docs, Connect to local MCP servers](https://modelcontextprotocol.io/docs/develop/connect-local-servers)). Add your server with full paths:

```json
{
  "mcpServers": {
    "corner-basket": {
      "command": "/full/path/to/corner-basket-mcp/.venv/bin/python",
      "args": ["/full/path/to/corner-basket-mcp/server.py"]
    }
  }
}
```

Quit the app completely and open it again. Your tools show up under your connectors.

The paths have to be full paths. A short path like `server.py` is the most common reason a server doesn't show up.
</details>

## Quick check

<details>
<summary>1. How does a host like Claude Code know how to start your server?</summary>

You tell it the command, like the full path to your Python and your `server.py`. The host starts that program and talks to it over stdio.
</details>

<details>
<summary>2. Why test in the MCP Inspector before connecting to Claude?</summary>

The Inspector shows exactly what Claude will see, the tool names, descriptions and results, without Claude guessing in between. If a tool is wrong there, it'll be wrong in Claude too.
</details>

<details>
<summary>3. You asked Claude to pay, and it couldn't. Why is that safer than a rule saying "never pay"?</summary>

A rule is something Claude reads and usually follows. A tool that doesn't exist can't be called at all.
</details>

---

**Next: [Part 4 (Make it safe to use for real)](part-4-make-it-safe.md)** | [Back to the lesson](README.md)
