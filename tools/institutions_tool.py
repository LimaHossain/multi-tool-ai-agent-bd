import sqlite3
from langchain.tools import tool

@tool
def institutions_db_tool(query: str):
    """Use this tool for institutional queries in Bangladesh."""

    conn = sqlite3.connect("data/institutions.db")
    cursor = conn.cursor()

    cursor.execute(query)
    result = cursor.fetchall()

    conn.close()

    return str(result)