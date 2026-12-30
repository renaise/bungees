"""Write the bungees plugin from the site's roster, so the plugin, the site and /mcp say the same thing.
Run: python3 build.py [path/to/roster.json]. Then commit what changed. Never hand-edit the generated files."""
import json, pathlib, re, sys
here = pathlib.Path(__file__).parent
src = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here.parent / "Websites/bungees.codexfoundry.com/src/roster.json"
r = json.loads(src.read_text())
VERSION, URL, SITE = "1.1.1", r["mcp_url"], "https://bungees.codexfoundry.com"
SAY = "Mother reads a request and hands it to one of six bungees. Your agent does the work inside its rules."
by = {"name": "Codex Foundry", "url": "https://codexfoundry.com"}
def put(path, value):
    p = here / path; p.write_text(value if isinstance(value, str) else json.dumps(value, indent=2, ensure_ascii=False) + "\n")
put(".claude-plugin/marketplace.json", {"name": "codex-foundry", "description": "Plugins by Codex Foundry.", "owner": by,
    "plugins": [{"name": "bungees", "source": "./plugins/bungees", "description": SAY}]})
put("plugins/bungees/.claude-plugin/plugin.json", {"name": "bungees", "version": VERSION, "description": SAY, "author": by, "homepage": SITE, "license": "MIT",
    "keywords": ["agents", "delegation", "projects", "operations"]})
put("plugins/bungees/.mcp.json", {"mcpServers": {"bungees": {"type": "http", "url": URL}}})
names = ", ".join(d["id"] for d in r["desks"])
desks = "\n\n".join(f"### {d['id']} · {d['slot']} {d['folder']}\n\n{d['remit']}\n\n- Tasks: {', '.join(d['tasks'])}\n- Example: “{d['ask']}”\n- Listens for: {', '.join(d['words'])}" for d in r["desks"])
rules = "\n".join(f"- **{x['title']}** {x['body']}" for x in r["rules"])
put("plugins/bungees/skills/mother/SKILL.md", f"""---
name: mother
description: Hand a work request to the one bungee that owns it, then do the work as that bungee. Use when the person says "ask mother", "bungees", or names a bungee ({names}).
---

# Mother

{r['chief']['remit']}

1. If the person named a bungee, use that one.
2. Otherwise call the `mother` tool on the bungees server with the request in plain words. If the tool is not available, choose from the list below.
3. If more than one fits, ask the person which. Do not guess.
4. Say which bungee has it, in one line.
5. Do the work as that bungee, with the tools and files you already have, inside the rules.

The server only chooses. It does no work, stores nothing and sees no files. Send it the request, never passwords, keys or private documents.

## Rules

{rules}

## The bungees

{desks}
""")
put("README.md", f"""# bungees

{SAY}

Site: {SITE}

## Clone it and make it yours

The six are a starting set. Every bungee's name, folder, tasks and rules live in one file, so you can rename them, swap them or add your own.

```
git clone https://github.com/renaise/bungees.git
```

1. Open `plugins/bungees/skills/mother/SKILL.md` and edit the list under "The bungees". Change the rules above it if you need to. If you rename a bungee, change its name in the `description` at the top too.
2. Delete `plugins/bungees/.mcp.json`. That file connects the shared server, which always uses the original six. Without it, Mother picks from your list.
3. In Claude Code, add your copy instead of ours:

```
/plugin marketplace add ./bungees
/plugin install bungees@codex-foundry
/reload-plugins
```

The six as they come: {", ".join(f"{d['id']} ({d['folder']})" for d in r["desks"])}.

To use them unchanged, follow the steps for your client below.

## Claude Code

```
/plugin marketplace add renaise/bungees
/plugin install bungees@codex-foundry
/reload-plugins
```

## Claude on the web and desktop

Open Customize, then Plugins. Choose Add, Add marketplace, and enter `renaise/bungees`. Then connect the bungees server on the plugin's page.

## Codex

```
codex plugin marketplace add renaise/bungees
codex plugin add bungees@codex-foundry
```

Start a new session afterwards.

## ChatGPT on the web

1. Open chatgpt.com/plugins and press the plus button.
2. Choose Add custom MCP server and name it bungees.
3. Paste `{URL}` and choose No authentication.
4. Create it as a plugin, install it, start a new chat and type `@`.

OpenAI documents this for Business, Enterprise and Edu. In a managed workspace, an admin may need to allow it.

## Anything else that speaks MCP

Add `{URL}` as a streamable HTTP server. It needs no account or key.

## What it sees

The server receives the request you send it and answers with a bungee, its folder and its rules. The code does not store requests, call a model or read files.

## License

MIT. Use it, change it and share it; keep the copyright notice.

---

Everything in `plugins/` and `.claude-plugin/` is written by `build.py` from the roster behind the site. That roster isn't in this repo, so edit the files directly in your clone.
""")
print("bungees", VERSION, "from", src)
