import sqlite3
from langchain.tools import tool

@tool
def restaurants_db_tool(query: str):
    """Use this tool for restaurant related queries."""

    conn = sqlite3.connect("data/restaurants.db")
    cursor = conn.cursor()

    cursor.execute(query)
    result = cursor.fetchall()

    conn.close()

    return str(result)