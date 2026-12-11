from typing import Literal
import sqlite3
from pathlib import Path
from mcp.server import MCPServer

DB_PATH = Path(__file__).parent / "bookmarks.db"

mcp = MCPServer("BookmarkVault")


def db_init() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS bookmarks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            category TEXT NOT NULL
            )
            """
        )

db_init()



@mcp.tool()
def save_bookmark(url: str, category: Literal["ai", "jobs", "docs"] = "ai",) -> dict[str, str | int]:
    """Save a bookmark to the database with its category.('ai', 'jobs', 'docs')"""
    clean_url = url.strip()
    if not clean_url:
        raise ValueError("URL canot be empthy.")
   
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(
            "INSERT INTO bookmarks (url, category) VALUES (?, ?)",
            (clean_url, category)
        )

    bookmark_id = cursor.lastrowid  

    return {
        "id" : int(bookmark_id or 0),
        "url" : clean_url,
        "category" : category, 
    }  

   
@mcp.tool()
def delete_bookmark(bookmark_id: int) -> dict[str, str | int]:
    """Delete a bookmark from the database by its ID."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(
            "DELETE FROM bookmarks WHERE id = ?", (bookmark_id,)
        )
    if cursor.rowcount == 0:
        raise ValueError(f"Bookmark {bookmark_id} not found.")

    return {
        "deleted_id" : bookmark_id,
        "status" : "Deleted",
}


if __name__== "__main__":
    mcp.run()