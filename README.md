# 🧠 Amazon Playwright-Pytest with MCP Integration

## 📘 Overview
This project demonstrates automation testing on Amazon's website using **Playwright + Pytest** with an **MCP (Model Context Protocol)** integration layer.
MCP allows you to run and manage tests **via natural language** commands interpreted by an AI agent (e.g., GPT-5).

---

## 🧰 Setup

### 1️⃣ Install dependencies
```bash
pip install -r requirements.txt
playwright install
```

### 2️⃣ Start the MCP server
```bash
python mcp_server.py
```

---

## 🤖 Using Plain English Commands (via GPT-5 MCP Tool)

1. Go to **ChatGPT → Developer → Add Local MCP Tool**
2. Enter:
```
http://localhost:5000/.well-known/ai-plugin.json
```
3. Then ask:
- “Run all smoke tests”
- “Create test for searching iPhone 15”

GPT will call the MCP server to execute or create tests dynamically.
# amazon-playwright-pytest-mcp
