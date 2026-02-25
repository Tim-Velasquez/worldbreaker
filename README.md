<div align="center">

# worldbreaker

**MCP server and agent framework for fitness management — running and powerlifting.**

[![Python](https://img.shields.io/badge/python-3.12%2B-blue?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![uv](https://img.shields.io/badge/uv-package%20manager-purple?logo=python&logoColor=white)](https://docs.astral.sh/uv/)
[![FastMCP](https://img.shields.io/badge/FastMCP-2.0%2B-green)](https://github.com/jlowin/fastmcp)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Code style: ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

</div>

---

## What is worldbreaker?

worldbreaker is a local [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server that connects Claude Desktop to your personal fitness data. It pulls training activity from Garmin Connect, fetches insights from fitness influencers on YouTube, and exposes tools and prompt templates that let Claude act as an elite coach — analyzing your performance, spotting trends, and generating training plans tailored to running and powerlifting.

**Key capabilities:**
- Pull your Garmin activity history into a local SQLite database
- Query recent training data and generate trainer-level analysis prompts
- Scrape YouTube channels for coaching content and transcripts
- Centralized prompt templates (LangChain-compatible) stored as plain text in `prompts.toml`
- All configuration in a single `config.toml` — no scattered environment variables

---

## Stack

| Layer | Tool | Purpose |
|---|---|---|
| **Runtime** | Python 3.12+ | Language |
| **Package manager** | [uv](https://docs.astral.sh/uv/) | Dependency resolution, virtual env, script runner |
| **MCP framework** | [FastMCP](https://github.com/jlowin/fastmcp) | Expose tools to Claude Desktop via MCP protocol |
| **Garmin data** | [garminconnect](https://github.com/cyberjunky/python-garminconnect) | Fetch activities, heart rate, and metrics from Garmin Connect |
| **YouTube data** | [yt-dlp](https://github.com/yt-dlp/yt-dlp) + [youtube-transcript-api](https://github.com/jdepoix/youtube-transcript-api) | Video metadata and transcripts from influencer channels |
| **Database** | SQLite (stdlib) | Local persistence for Garmin activity data |
| **Config** | TOML (stdlib `tomllib`) | `config.toml` for settings, `prompts.toml` for LLM prompts |
| **Linter** | [ruff](https://github.com/astral-sh/ruff) | Fast Python linting and import sorting |
| **Test runner** | [pytest](https://pytest.org/) | Unit and integration tests |

---

## Project structure

```
worldbreaker/
├── config.toml          # App settings, Garmin credentials, YouTube channels
├── prompts.toml         # All LLM prompt templates (plain text, {slot} syntax)
├── pyproject.toml       # Project definition, dependencies, scripts
├── .python-version      # Pins Python 3.12
└── src/
    ├── config.py        # Singleton config loader (reads config.toml)
    ├── server.py        # FastMCP server entry point (3 tools)
    ├── data/
    │   ├── garmin.py    # Garmin Connect API client
    │   ├── db.py        # SQLite layer (init, upsert, query)
    │   └── youtube.py   # YouTube channel + transcript fetcher
    └── prompts/
        └── templates.py # Loads prompts.toml → named string constants
```

---

## Quick start

### 1. Prerequisites

| Requirement | Version | Install |
|---|---|---|
| Python | 3.12+ | [python.org](https://www.python.org/downloads/) or `pyenv install 3.12` |
| uv | latest | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| Claude Desktop | latest | [claude.ai/download](https://claude.ai/download) |
| Garmin Connect account | — | [connect.garmin.com](https://connect.garmin.com) |

---

### 2. Clone the repo

```bash
git clone https://github.com/Tim-Velasquez/worldbreaker.git
cd worldbreaker
```

---

### 3. Set up the environment

uv handles everything — it reads `.python-version`, creates the virtual environment, and installs all dependencies in one command:

```bash
uv sync --dev
```

This will:
- Download and pin **Python 3.12** if not already installed
- Create `.venv/` in the project root
- Install all runtime and dev dependencies from `uv.lock`
- Install the `worldbreaker` package in editable mode

You do **not** need to manually activate the virtual environment. All `uv run` commands use it automatically.

> **Verify the install:**
> ```bash
> uv run python -c "from config import config; print(config['app']['name'])"
> # → worldbreaker
> ```

---

### 4. Configure credentials

Edit `config.toml` and fill in your details:

```toml
[garmin]
email = "your.email@example.com"
password = "your_garmin_password"
db_path = "data/garmin.db"

[youtube]
channels = [
    "https://www.youtube.com/@YourFavoriteChannel/videos",
]
max_videos = 5
fetch_transcripts = true
```

> **Security note:** `config.toml` is listed in `.gitignore`. Never commit credentials.

---

### 5. Connect to Claude Desktop

Add the following to your Claude Desktop MCP config file:

- **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "worldbreaker": {
      "command": "uv",
      "args": [
        "--directory",
        "/absolute/path/to/worldbreaker",
        "run",
        "worldbreaker"
      ]
    }
  }
}
```

Replace `/absolute/path/to/worldbreaker` with the actual path on your machine (e.g. `/Users/you/projects/worldbreaker`).

**Restart Claude Desktop.** You should see a hammer icon (🔨) indicating the server loaded, and three tools available:
- `get_recent_training` — query your last N days of activity from SQLite
- `analyze_training` — returns a populated trainer-analysis prompt
- `get_influencer_insights` — fetches YouTube coaching content

---

### 6. Run the server locally (optional)

To test the server outside of Claude Desktop:

```bash
uv run worldbreaker
```

The server starts in stdio mode (how Claude Desktop communicates with it). Use `Ctrl+C` to stop.

---

## Development

```bash
# Lint
uv run ruff check src/

# Auto-fix lint issues
uv run ruff check --fix src/

# Run tests
uv run pytest

# Add a new dependency
uv add <package-name>

# Add a dev dependency
uv add --dev <package-name>
```

---

## Customizing prompts

All LLM prompt text lives in `prompts.toml`. Edit it directly — no Python changes needed:

```toml
[system]
training_agent = """
You are an elite training agent...
"""

[prompts]
trainer_analysis = """
Athlete: {athlete_name}
Goal: {goal}
...
"""
```

Templates use `{slot}` syntax, compatible with Python's `str.format()` and [LangChain `PromptTemplate`](https://python.langchain.com/docs/concepts/prompt_templates/).

---

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you'd like to change.

1. Fork the repo
2. Create a feature branch (`git checkout -b feat/your-feature`)
3. Commit your changes
4. Push and open a PR

---

## License

[MIT](LICENSE)
