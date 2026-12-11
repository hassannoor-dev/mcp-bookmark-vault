# MCP Bookmark Vault

A compact Model Context Protocol (MCP) server built in Python with SQLite for saving and managing categorized bookmarks (`ai`, `jobs`, and `docs`) over JSON-RPC 2.0. Built from scratch to let MCP-compatible AI assistants store and clean up reference URLs in a persistent local database.

## Features

- **Persistent SQLite Storage:** Initializes `bookmarks.db` relative to the server script (`Path(__file__).parent`) so background MCP clients resolve the database path consistently.
- **Category Enforcement:** Uses Python `Literal["ai", "jobs", "docs"]` annotations so `MCPServer` exposes strict category enums in the tool schema.
- **Safe SQL Operations:** Uses parameterized `?` queries for inserts and deletes, plus `cursor.rowcount` checks to raise clear errors when a bookmark ID does not exist.

## Tech Stack

- **Language:** Python 3.10+
- **Protocol SDK:** Official MCP Python SDK (`mcp[cli]`)
- **Database:** SQLite (`sqlite3`)

## Exposed MCP Tools

| Tool | Description |
| :--- | :--- |
| `save_bookmark(url, category)` | Validates and saves a URL under `ai`, `jobs`, or `docs` and returns its generated ID |
| `delete_bookmark(bookmark_id)` | Deletes a saved bookmark by integer ID and raises an error if not found |

## Setup & Local Testing

1. Clone the repository and enter the project folder:
   ```bash
   git clone [https://github.com/hassannoor-dev/mcp-bookmark-vault.git](https://github.com/hassannoor-dev/mcp-bookmark-vault.git)
   cd mcp-bookmark-vault
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Test the server interactively with the MCP Inspector:
   ```bash
   npx @modelcontextprotocol/inspector venv\Scripts\python.exe server.py
   ```