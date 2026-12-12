<sub>Extra: Build an MCP, Part 5 of 5 · about 10 min</sub>

# Wrap up

**In this part,** you'll check your server against the list, try the challenge and practise the questions you'd get in an interview.

## Common mistakes

- **Wrong:** ten tools that overlap. **Instead:** three or four small tools, each one doing one thing.
- **Wrong:** a description like "cart stuff". **Instead:** what it does, what it needs and its limits, written for Claude.
- **Wrong:** returning everything the app sends back. **Instead:** the few fields Claude actually needs.
- **Wrong:** a "never pay" line in the instructions, and a payment tool anyway. **Instead:** no payment tool at all.
- **Wrong:** a short path like `server.py` in your connector settings. **Instead:** full paths to your Python and your server.
- **Wrong:** putting it online with no login "just to test". **Instead:** keep it on your computer until the login and allow list are in.

## What I learned doing this

Building an MCP made AI tools click for me. A connector isn't magic. It's a menu someone wrote, and Claude reads it to decide what to do. Once I'd written one, I started reading every connector's tools before turning it on.

The other thing: the scary parts were never the code. They were the decisions. What can it change? What happens if it's wrong? Who else can reach it? I answered those first, and the build got a lot calmer.

## You're done when

- [ ] Your server has three or four tools, each with a description written for Claude
- [ ] Every tool has an honest `readOnlyHint`
- [ ] There's no tool that pays, sends or deletes without you
- [ ] `python -m pytest` passes, and no test touches a real account
- [ ] The MCP Inspector lists every tool, and each one does what its description says
- [ ] Claude used your tools to fill a cart, and couldn't pay for it
- [ ] Your safety list from Part 4 has five lines

## Challenge

Add a `remove_from_cart` tool. Write its description first, decide its `readOnlyHint`, and add a test for removing something that isn't in the cart. Then check it in the Inspector and ask Claude to swap the eggs for oat milk.

## Check yourself

<details>
<summary>1. In plain words, what is an MCP server?</summary>

A small program that gives an AI app like Claude a menu of actions it can take in another app. Claude reads each action's name and description, picks one when it fits and the server does the work.
</details>

<details>
<summary>2. What's the difference between the host, the client and the server?</summary>

The host is the AI app, like Claude. The client is the connection inside the host to one server. The server is the program offering tools, resources or prompts.
</details>

<details>
<summary>3. How would you decide which tools an MCP should have?</summary>

Start from what a person would actually ask, keep it to a few small tools, split the ones that look things up from the ones that change something, and leave out anything it must never do.
</details>

<details>
<summary>4. What would you check before connecting an MCP to a real account?</summary>

What it must never do, what each changing tool could get wrong, where the login lives, whether the connection is official and allowed by the terms, and whether it really needs to be online.
</details>

<details>
<summary>5. What's the risk of putting an MCP server online, and how do you handle it?</summary>

Anyone who finds the address can try it. Put a real login like OAuth in front of it, allow only your own account and cap the bill.
</details>

---

[Back to the extra](README.md) | [Back to the hub home](../../README.md)
