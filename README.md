# bungees

Mother reads a request and hands it to one of six bungees. Your agent does the work inside its rules.

Site: https://bungees.codexfoundry.com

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

The six as they come: pmbun (Projects), opsbun (Operations), devbun (Development), combun (Marketing), intelbun (Back Office), sandbun (Sandbox).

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
3. Paste `https://bungees.codexfoundry.com/mcp` and choose No authentication.
4. Create it as a plugin, install it, start a new chat and type `@`.

OpenAI documents this for Business, Enterprise and Edu. In a managed workspace, an admin may need to allow it.

## Anything else that speaks MCP

Add `https://bungees.codexfoundry.com/mcp` as a streamable HTTP server. It needs no account or key.

## What it sees

The server receives the request you send it and answers with a bungee, its folder and its rules. The code does not store requests, call a model or read files.

## License

MIT. Use it, change it and share it; keep the copyright notice.

---

Everything in `plugins/` and `.claude-plugin/` is written by `build.py` from the roster behind the site. That roster isn't in this repo, so edit the files directly in your clone.
