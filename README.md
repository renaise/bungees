# bungees

Mother reads a request and hands it to one of six bungees. Your agent does the work inside its rules.

Site: https://bungees.codexfoundry.com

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

---

Everything in `plugins/` and `.claude-plugin/` is written by `build.py` from the site's roster.
