import os, requests
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

# Load GITHUB-TOKEN from .env
load_dotenv()

mcp = FastMCP("github-commits")

@mcp.tool()
def list_commits(owner: str, repo: str, per_page: int = 5):
    """
    Return last N commits for a repo as compact dicts.
    """
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("GITHUB_TOKEN is not set.")
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "mcp-github-commits"
    }
    
    
    url = f"https://api.github.com/repos/{owner}/{repo}/commits"
    r = requests.get(url, headers=headers, params={"per_page": per_page})
    r.raise_for_status()
    
    out = []
    for c in r.json():
        out.append({
            "sha": c["sha"][:7],
            "message": c["commit"]["message"].split("\n")[0],
            "author": c["commit"]["author"]["name"],
            "date": c["commit"]["author"]["date"],
            "html_url": c.get("html_url"),
        })
    return out

if __name__ == "__main__":
    mcp.run()