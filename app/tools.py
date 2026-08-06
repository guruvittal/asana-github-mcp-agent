import os

from dotenv import load_dotenv
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

load_dotenv()

ASANA_TOKEN = os.environ.get("ASANA_ACCESS_TOKEN", os.environ.get("ASANA_PAT", ""))

GITHUB_TOKEN = os.environ.get(
    "GITHUB_PERSONAL_ACCESS_TOKEN", os.environ.get("GITHUB_TOKEN", "")
)

# Asana MCP Toolset
asana_toolset = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command="npx",
            args=["-y", "@roychri/mcp-server-asana"],
            env={
                "ASANA_ACCESS_TOKEN": ASANA_TOKEN,
                "ASANA_PAT": ASANA_TOKEN,
            },
        ),
    )
)

# GitHub MCP Toolset
github_toolset = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command="npx",
            args=["-y", "@modelcontextprotocol/server-github"],
            env={
                "GITHUB_PERSONAL_ACCESS_TOKEN": GITHUB_TOKEN,
            },
        ),
    )
)
