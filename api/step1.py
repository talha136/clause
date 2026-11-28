import asyncio
from langchain.mcp import MCPAdapter

SERVER = {"mcpservers": {"postgres": {
    "command": "uvx",
    "arg": ["postgres-mcp@0.3.0"],
    "env": {"DATABASE_URI": "postgresql://postgres:Rizwan%@localhost"}
}}}