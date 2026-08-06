# Asana & GitHub MCP Agent

An intelligent project management and engineering assistant powered by **Google ADK (Agent Development Kit)** and **Gemini**. This agent seamlessly integrates with **Asana** and **GitHub** using the **Model Context Protocol (MCP)** to allow natural language interaction with your tasks, repositories, pull requests, issues, and workflows.

---

## 🌟 Key Features

- **Asana Integration**:
  - Task management: create, update, search, and manage tasks and subtasks.
  - Project management: query projects, sections, task counts, statuses, tags, and stories/comments.
  - Workspace management: list workspaces and team resources.
- **GitHub Integration**:
  - Repository management: search repositories, list commits, view/create/update files.
  - Issues & Pull Requests: search, create, review, and comment on issues and PRs.
- **Model Context Protocol (MCP)**:
  - Dynamically connects to MCP servers (`@roychri/mcp-server-asana` and `@modelcontextprotocol/server-github`) via `google-adk`'s `McpToolset`.

---

## 📁 Project Structure

```
.
├── app/                        # Core agent code
│   ├── agent.py               # Root Agent definition & instructions (asana_github_agent)
│   ├── tools.py               # MCP Toolset definitions (Asana & GitHub)
│   ├── fast_api_app.py        # FastAPI server integration
│   └── app_utils/             # Agent helpers and utilities
├── tests/                      # Testing suite
│   ├── unit/                  # Unit tests
│   ├── integration/           # Integration tests
│   └── eval/                  # Agent evaluation sets
├── .env.example                # Example environment variable template
├── Dockerfile                  # Containerization specification
├── pyproject.toml              # Project dependencies and tool configuration
└── README.md                   # Project documentation
```

---

## 📋 Prerequisites

Before running the project, ensure you have installed:

1. **Python 3.12+** and **`uv`**: Fast Python package manager ([Installation Guide](https://docs.astral.sh/uv/getting-started/installation/)).
2. **Node.js / `npx`**: Required to run MCP servers via `npx`.
3. **`agents-cli`**: Installed globally via `uv`:
   ```bash
   uv tool install google-agents-cli
   ```
4. **Google Cloud SDK**: For Vertex AI / Gemini integration ([Installation Guide](https://cloud.google.com/sdk/docs/install)).

---

## ⚙️ Environment Setup

Copy `.env.example` to `.env` and fill in your access tokens:

```bash
cp .env.example .env
```

Configure your tokens in `.env`:

```env
# GitHub Personal Access Token (classic with 'repo' scope or fine-grained PAT)
GITHUB_PERSONAL_ACCESS_TOKEN=your_github_pat_here

# Asana Personal Access Token
ASANA_ACCESS_TOKEN=your_asana_token_here
```

---

## 🚀 Quick Start

1. **Install Dependencies**:
   ```bash
   agents-cli install
   ```

2. **Launch Interactive Playground**:
   ```bash
   agents-cli playground
   ```
   This starts the local web interface to test agent interactions interactively.

3. **Run ADK Commands**:
   You can also run ADK directly:
   ```bash
   uv run adk
   ```

---

## 🛠️ Development & Testing

| Command | Description |
| ------- | ----------- |
| `agents-cli install` | Install all dependencies with `uv` |
| `agents-cli playground` | Launch local interactive web UI |
| `agents-cli lint` | Run code quality checks (`ruff`, `codespell`, etc.) |
| `uv run pytest tests/unit tests/integration` | Execute unit and integration tests |
| `agents-cli eval run` | Run agent evaluation sets |

---

## 🚀 Infrastructure & Deployment

1. **GCP Project Setup**:
   ```bash
   gcloud config set project <your-project-id>
   ```

2. **Deploy Agent**:
   ```bash
   agents-cli deploy
   ```

3. **Infrastructure & CI/CD**:
   - `agents-cli scaffold enhance`: Add Terraform infrastructure and GitHub Actions CI/CD.
   - `agents-cli infra cicd`: Automated one-command setup for full CI/CD pipeline.

---

## 📊 Observability

Built-in telemetry automatically exports traces and metrics to Google Cloud Trace, BigQuery, and Cloud Logging via OpenTelemetry instrumentation.

