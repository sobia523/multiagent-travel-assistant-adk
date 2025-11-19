# Travel Planner – Multi-Agent Application

An experimental multi-agent travel concierge built on **Google Agent Development Kit (ADK)** that researches destinations, surfaces events & nearby places, and inspires trip ideas using intelligent agent orchestration and open geodata.

## 🌍 Overview

This project demonstrates a lightweight travel planning assistant that composes several specialized agents into a powerful travel planning system. The application can:

- **Suggest destinations & trip ideas** based on user preferences
- **Surface relevant travel news & events** with web-grounded search
- **Find nearby places** (hotels, cafes, landmarks) using OpenStreetMap data (no API key required)
- **Geocode and contextualize** location information for better planning

Built with Python 3.11+, **uv** for dependency management, and minimal external dependencies.

---

## ✨ Key Features

| Feature | Details |
|---------|---------|
| **Multi-Agent Orchestration** | Google ADK Agent and AgentTool composition |
| **Web Search Grounding** | Fetches real-time travel news and events |
| **Free Place Lookup** | Powered by OpenStreetMap (Overpass + Nominatim) |
| **Location Intelligence** | Geocoding and contextual location insights |
| **Fast Workflows** | Python dependency management via `uv` |
| **Minimal Dependencies** | geopy, google-adk, python-dotenv |

---

## 🏗️ Architecture

\`\`\`
root_agent (travel_planner_main)
    └─ travel_inspiration_agent
        ├─ news_agent (web search grounding)
        └─ places_agent (nearby places via Overpass + Nominatim)

Tools:
  • google_search_grounding   → AgentTool for bullet-point search results
  • location_search_tool       → FunctionTool: find_nearby_places_open()
\`\`\`

### Component Reference

| Component | File | Purpose |
|-----------|------|---------|
| `root_agent` | `travel_planner/agent.py` | Entry point; orchestrates inspiration agent |
| `travel_inspiration_agent` | `travel_planner/supporting_agents.py` | Guides destination discovery |
| `news_agent` | `travel_planner/supporting_agents.py` | Fetches travel events & news |
| `places_agent` | `travel_planner/supporting_agents.py` | Recommends specific places |
| `google_search_grounding` | `travel_planner/tools.py` | AgentTool wrapper for search |
| `location_search_tool` | `travel_planner/tools.py` | OSM-powered place finder |

---

## 📋 Prerequisites

- **Python 3.11+**
- **macOS / Linux** (Windows via WSL recommended)
- **Google API Key** – for ADK models and tools
- **Homebrew** (optional, for installing `uv`)

---

## 🚀 Setup

### 1. Install `uv`

Choose one method:

\`\`\`bash
# macOS (Homebrew)
brew install uv

# Universal installer
curl -LsSf https://astral.sh/uv/install.sh | sh
\`\`\`

### 2. Create Virtual Environment

\`\`\`bash
uv venv .venv
source .venv/bin/activate  # zsh/bash
# or on Windows: .venv\Scripts\activate
\`\`\`

### 3. Install Dependencies

\`\`\`bash
uv sync
\`\`\`

### 4. Configure Environment Variables

Create a `.env` file in the project root:

\`\`\`env
GOOGLE_API_KEY=your_key_here
\`\`\`

The project automatically loads this via `python-dotenv`.

---

## 🎯 Usage

### Quick Start

Run the basic example:

\`\`\`bash
uv run python main.py
\`\`\`

### Interactive Example (Python REPL)

\`\`\`python
from travel_planner.agent import root_agent

query = "Family-friendly summer trip in Europe near beaches"
response = root_agent.run(query)
print(response)
\`\`\`

### Using Sub-Agents

\`\`\`python
from travel_planner.supporting_agents import travel_inspiration_agent

result = travel_inspiration_agent.run("Find boutique hotels near the Eiffel Tower")
print(result)
\`\`\`

---

## 📁 Project Structure

\`\`\`
travel-planner-with-adk/
├── main.py                              # Entry point
├── pyproject.toml                       # Project metadata & dependencies
├── README.md                            # This file
├── .env                                 # Environment variables (create yourself)
├── .venv/                               # Virtual environment
└── travel_planner/
    ├── __init__.py
    ├── agent.py                         # Root agent orchestration
    ├── supporting_agents.py             # News, places, inspiration agents
    ├── tools.py                         # Search & location tools
    └── __pycache__/                     # Ignored
\`\`\`

---

## 🔧 Development Workflow

\`\`\`bash
# Add a new dependency
uv add rich

# Update lock file and install
uv sync

# Run a specific module
uv run python -m travel_planner.agent

# Export requirements (optional)
uv export --format requirements-txt > requirements.txt
\`\`\`

---

## 🌲 Extending the Project

**Future enhancements:**

- 💰 **Budgeting Tool** – Currency conversion and cost estimation
- 📅 **Itinerary Serialization** – Export to JSON / Markdown
- ⚡ **Query Caching** – Cache geocoding and Overpass results
- 🛡️ **Rate Limiting** – Graceful fallback for API throttling
- 🗺️ **Map Integration** – Visualize destinations and nearby places
- 🎒 **Packing Assistant** – Weather-aware packing suggestions

---

## ⚠️ Error Handling & Edge Cases

| Issue | Cause | Solution |
|-------|-------|----------|
| Empty geocode results | Location not found | Returns helpful message |
| Overpass API throttling | Rate limiting | Implement retry/backoff logic |
| Empty search results | Query too specific | Broaden search terms |
| ADK auth failures | Missing API key | Verify `.env` and exports |

---

## 🐛 Troubleshooting

| Problem | Likely Cause | Fix |
|---------|--------------|-----|
| `ModuleNotFoundError` | Virtual env not activated | `source .venv/bin/activate` |
| Slow Overpass responses | Rate limiting | Reduce search radius |
| Empty results | Query too specific | Use broader terms (e.g., "hotel" vs brand) |
| ADK auth failures | Invalid API key | Check `.env` configuration |

---

## 📜 License

No explicit license provided. Consider adding an OSS license (MIT, Apache 2.0, etc.) for clarity.

---

## ⚡ Disclaimer

This is an **experimental prototype**; responses may contain inaccuracies. Always verify critical travel details:
- Visa requirements
- Safety advisories
- Current travel restrictions
- Real-time pricing and availability

---

## 💝 Credits

Made with ❤️ using multi-agent patterns, Google ADK, and fast Python tooling.

---