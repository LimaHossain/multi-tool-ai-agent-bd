import sqlite3
from langchain.tools import tool

@tool
def hospitals_db_tool(query: str):
    """Use this tool for hospital related questions in Bangladesh."""

    conn = sqlite3.connect("data/hospitals.db")
    cursor = conn.cursor()

    cursor.execute(query)
    result = cursor.fetchall()

    conn.close()

    return str(result)