# 🧠 Multi-Container MCP System — Math & Web Search Tools

This project demonstrates a **multi-container Model Context Protocol (MCP)** system consisting of two independent microservices:

- 🧮 **Golang MCP Server** → provides **Mathematical Tooling**
- 🌐 **Python MCP Server** → provides **Web Search Tooling**
- 🧩 **Python Client** → interacts with both servers through Docker’s internal network

The entire environment is orchestrated via **Docker Compose** for reproducible multi-service deployment, and includes a local client workflow using a Python virtual environment for testing.


---

## 🚀 Overview

This architecture is designed to showcase **multi-agent, multi-container coordination** under a single Docker Compose environment:

| Component | Language | Role | Port |
|------------|-----------|------|------|
| 🧮 Golang MCP | Go | Provides mathematical computation tools (e.g., arithmetic, algebraic expressions) | `8080` |
| 🌐 Python MCP | Python | Provides web search capabilities via API-based retrieval | `8081` |
| 🧩 Python Client | Python | Connects to both MCP servers and routes tasks | Local |

---

## ⚙️ Prerequisites

- Docker & Docker Compose installed  
- Python 3.9+ for local client testing  
- API keys set in `MCP_Servers/APIKEY.sh`

---

## 🧾 Setup Instructions

### Clone the Repository
```bash
git clone https://github.com/yourusername/mcp-multi-server.git
cd mcp-multi-server

./setup.sh
```

Client Side for invoking MCP Servers 
```bash
python client.py
```

