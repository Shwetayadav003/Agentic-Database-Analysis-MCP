# Agentic-Database-Analysis-MCP
# Agentic Database Analyst (MCP Server)

An advanced Model Context Protocol (MCP) server built from scratch using Python and FastMCP. This project enables LLM agents (like Claude Desktop) to safely interact with local SQLite databases using natural language, bridging the gap between Generative AI and structured data.

## 📸 Demo
<img width="940" height="425" alt="image" src="https://github.com/user-attachments/assets/df4b553f-4cf6-4cf4-8c3a-4e2466c915ef" />

## 🚀 Key Features
* **MCP Compliant:** Implements the latest Model Context Protocol standards for seamless LLM tool integration.
* **Secure Tooling:** Exposes a custom `execute_safe_query` tool that strictly enforces `SELECT` statements, preventing destructive SQL injection or unauthorized data modification.
* **Schema Discovery:** Exposes database schemas as an MCP `Resource` so the LLM understands the data structure before writing queries.
* **Backend Integration:** Built with a lightweight SQLite backend and `FastMCP` for high-performance, standard I/O (stdio) transport.

## 🛠️ Tech Stack
* **Language:** Python 3.10+
* **Framework:** FastMCP
* **Database:** SQLite
* **AI Client:** Claude Desktop

## 💻 How to Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/Shwetayadav003/mcp-db-analyst.git
cd mcp-db-analyst
