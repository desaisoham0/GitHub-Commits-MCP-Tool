# GitHub Commits MCP Tool
Simple tool that lets a local LLM call the GitHub API through an MCP server and return the last N commits for a repository. Your token stays in your server process. The model never sees it.

## What this does
* Expose one MCP tool: `list_commits(owner, repo, per_page=5)`
* Calls `GET /repos/{owner}/{repo}/commits` and return compact JSON
* Runs with any MCP-aware client and any local Ollama model

## How it works
1. You start an MCP client with a model.
2. The client spawns `server.py` over stdio.
3. The model invokes `list_commit` with args.
4. The server hits GitHub's REST API and returns JSON.

## Project structure
```bash
.
├─ server.py          # MCP server with list_commits tool
├─ pyproject.toml     # deps: mcp, requests, python-dotenv
├─ .env               # GITHUB_TOKEN=...
└─ README.md
```

## Prerequisites
* Python 3.10+
* Ollama with a local model
* A github Personal Access Token in `.env`

## Setup
```bash
# From the repo root
python3 -m venv .venv
source .venv/bin/activate

pip install -U pip
pip install -e .        # uses pyproject.toml

# Pull a local model for Ollama (choose one you like)
ollama pull qwen2.5
```

Quick sanity test (optional):
```bash
python server.py
```

## Run
Start the MCP client and point it at the server script:
```bash
source .venv/bin/activate
ollmcp --model qwen2.5 --mcp-server "${pwd}/server.py"
```
Example of asking model:
```bash
List the last 5 commit for owner=username repo=repo-name
```

## Screenshot
![Tool output](Screenshot.png)

