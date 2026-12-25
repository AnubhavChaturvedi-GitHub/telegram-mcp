<picture>
  <source media="(min-width: 640px) and (prefers-color-scheme: dark)" srcset=".github/readme/banner-dark.svg">
  <source media="(min-width: 640px) and (prefers-color-scheme: light)" srcset=".github/readme/banner-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/banner-dark-phone.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/readme/banner-light-phone.svg">
  <img alt="Telegram MCP: Your Telegram, with a gate. An AI assistant can read and search your chats. Every change needs a clear confirm." src=".github/readme/banner-light.svg" width="100%">
</picture>

<img alt="30 tools" src=".github/readme/pill-30-tools.svg" height="26"> <img alt="20 need a yes" src=".github/readme/pill-20-need-a-yes.svg" height="26"> <img alt="Python 3.12" src=".github/readme/pill-python-3-12.svg" height="26"> <img alt="MIT licence" src=".github/readme/pill-mit-licence.svg" height="26">

A normal Telegram bot sees only what people send to the bot. This server signs in as **you**, so your assistant can find that one message from last March, sum up the unread chats, and send a reply in your name. That is a lot of power, so there is a gate.

<picture>
  <source media="(min-width: 640px)" srcset=".github/readme/gate.svg">
  <img alt="Terminal: You: send_message(chat=&quot;...&quot;, text=&quot;...&quot;) / REFUSED. 'send_message' changes the real Telegram account. Ask the human to approve, then call again with confirm=true." src=".github/readme/gate-phone.svg" width="100%">
</picture>

<sub>A real refusal from the server.</sub>

## Start

```bash
git clone https://github.com/AnubhavChaturvedi-GitHub/telegram-mcp.git && cd telegram-mcp
python3.12 -m venv .venv && ./.venv/bin/pip install -r requirements.txt
cp .env.example .env
```

Put your `TG_API_ID` and `TG_API_HASH` from [my.telegram.org](https://my.telegram.org) (API development tools) into `.env`. Then sign in once. The code arrives inside the Telegram app, not by SMS.

```bash
./.venv/bin/python auth.py send +91XXXXXXXXXX mcp
./.venv/bin/python auth.py code 12345 mcp
```

Connect it to Claude Code:

```bash
claude mcp add telegram -- "$PWD/.venv/bin/python" "$PWD/mcp_server.py"
```

<details>
<summary>Claude Desktop and other apps</summary>

Any MCP app that starts a local program can use it. For Claude Desktop, in `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "telegram": {
      "command": "/full/path/telegram-mcp/.venv/bin/python",
      "args": ["/full/path/telegram-mcp/mcp_server.py"]
    }
  }
}
```

</details>

## How it works

<picture>
  <source media="(min-width: 640px) and (prefers-color-scheme: dark)" srcset=".github/readme/how-dark.svg">
  <source media="(min-width: 640px) and (prefers-color-scheme: light)" srcset=".github/readme/how-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/how-dark-phone.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/readme/how-light-phone.svg">
  <img alt="How it works: 1. You ask: In your AI app: &quot;What did I miss today?&quot; 2. It picks a tool: 10 tools only read. 20 tools change something. 3. The gate: A change without confirm=true is refused. 4. Telegram: The call runs as you, not as a bot." src=".github/readme/how-light.svg" width="100%">
</picture>

## The 30 tools

| | Tools |
|:--|:--|
| **Read** (10, free) | `list_chats` `unread_digest` `read_chat` `search_messages` `find_contact` `chat_info` `list_contacts` `list_deleted_accounts` `get_status` `list_tools` |
| **Change** (14, need a yes) | `send_message` `reply_to` `forward` `send_file` `edit_message` `mark_read` `mark_all_read` `archive_chat` `mute_chat` `pin_chat` `set_mode` `set_note` `propose_tool` `disable_tool` |
| **Delete** (6, need a yes) | `delete_chat` `clear_history` `delete_messages` `leave_chat` `block_user` `delete_deleted_account_chats` |

A name is matched only against your own chats. If two chats fit, it asks which one and does not guess. A stranger can be reached only with an exact `@username`.

## Read this before you use it

- **The gate is a word, not a lock.** The assistant itself sets `confirm=true`. Keep your AI app's own "Allow?" question switched on for this server.
- **`propose_tool` lets the assistant write and load new code.** The check on that code is a list of blocked words, not a wall. A tested example ran a command on the computer. Switch this tool off in your app if you do not need it.
- **`data/*.session` is your whole account.** Do not copy or share it. Git ignores it.
- **Telegram limits accounts that act like machines.** Do not send bulk messages to strangers.
- `MCP_REQUIRE_CONFIRM=destructive` or `none` opens the gate wider. The default is `all`.

## Also inside

`jarvis.py` is a private bot in front of the same tools, with real Send, Edit and Cancel buttons in Telegram. It needs a bot token and an NVIDIA key. Start it with `./run.sh`. Use the bot or the MCP server, not both on one sign-in.

<details>
<summary>What building it taught me</summary>

1. **Bulk work gets slowed down.** 40 deletes in a row are mostly refused. `_bulk()` waits as long as Telegram asks, tries again, and reports how many really worked.
2. **Models send `{"": ""}` to tools without arguments.** Python then stops. Every argument is checked against the function first.
3. **A tool the AI wrote can be wrong without an error.** One always returned an empty profile text. Run a new tool once and look at the answer.
4. **Model names get old.** Ask the service for its list and test, do not copy a name from a page.

</details>

## Licence

[MIT](LICENSE)

---

<sub>The disc on top is a row of still drawings and one line of CSS. <a href="https://github.com/AnubhavChaturvedi-GitHub">See how it moves</a>. Made by Anubhav Chaturvedi in Bengaluru, India · <a href="https://www.youtube.com/@NetHyTech">YouTube</a> · <a href="https://www.linkedin.com/in/anubhav-chaturvedi-/">LinkedIn</a></sub>
