import sqlite3
from fastmcp import FastMCP

# Initialize the MCP Server
mcp = FastMCP("DatabaseAnalyst")

# Helper function to connect to DB
def get_db_connection():
   conn = sqlite3.connect('C:\\Users\\sy413\\mcp-db-analyst\\company.db')
   conn.row_factory = sqlite3.Row
   return conn

# --- RESOURCE: Expose the schema ---
@mcp.resource("db://schema")
def get_schema() -> str:
    """Get the database schema (table structures)."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT name, sql FROM sqlite_master WHERE type='table';")
    schema = cursor.fetchall()
    conn.close()
    
    schema_text = ""
    for row in schema:
        schema_text += f"Table: {row['name']}\nSchema: {row['sql']}\n\n"
    return schema_text

# --- TOOL 1: Safe Read-Only Query ---
@mcp.tool()
def execute_safe_query(sql_query: str) -> str:
    """Execute a read-only SQL query. ONLY SELECT statements are allowed."""
    # Security: Block any write operations
    if not sql_query.strip().upper().startswith("SELECT"):
        return "Error: Only SELECT queries are allowed for security reasons."
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(sql_query)
        rows = cursor.fetchall()
        conn.close()
        
        if not rows:
            return "Query executed successfully, but returned no results."
        
        result = [dict(row) for row in rows]
        return str(result)
    except Exception as e:
        return f"Database error: {str(e)}"

# --- TOOL 2: Get Table Info ---
@mcp.tool()
def get_table_row_count(table_name: str) -> str:
    """Get the number of rows in a specific table."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
        count = cursor.fetchone()[0]
        conn.close()
        return f"The table '{table_name}' has {count} rows."
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    # Run the server using stdio
    mcp.run(transport="stdio")