# Autonomous Research Assistant

A multi-agent AI system for comprehensive research and analysis, powered by CrewAI, LangChain, and ChromaDB.

## Overview

This system uses multiple specialized AI agents working together to conduct thorough research on any topic. The agents collaborate through CrewAI orchestration, use RAG (Retrieval Augmented Generation) for knowledge management, and communicate through a standardized MCP (Model Context Protocol) interface.

## Architecture

```
User Interface (Streamlit)
         ↓
FastAPI Backend
         ↓
CrewAI Orchestration
         ↓
5 Specialized Agents → MCP Tool Server → External APIs
         ↓
RAG System (LangChain + ChromaDB)
         ↓
Research Report
```

## Agents

1. **Planner Agent**: Creates research strategy and breaks down topics into subtasks
2. **Search Agent**: Finds relevant sources using Tavily, Arxiv, and Wikipedia
3. **Reader Agent**: Processes documents and indexes them into vector database
4. **Fact Checker**: Verifies information and checks consistency across sources
5. **Report Writer**: Generates comprehensive research reports with citations

## Features

- Multi-source search (Web, Academic papers, Wikipedia)
- RAG-based information retrieval
- Fact verification and consistency checking
- Comprehensive report generation
- Beautiful web interface
- REST API for integration
- MCP standardized tool interface

## Installation

### Prerequisites

- Python 3.9+
- pip or conda

### Setup

1. Clone the repository:
```bash
cd autonomous-research-assistant
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp .env.example .env
# Edit .env and add your API keys
```

### Required API Keys

- **Google Gemini API Key**: For LLM (Gemini 1.5 Pro)
- **Tavily API Key**: For web search

### Optional API Keys

- **OpenAI API Key**: For GPT models (if you want to switch)
- **Anthropic API Key**: For Claude models (if you want to switch)

Get your API keys:
- Google Gemini: https://makersuite.google.com/app/apikey
- Tavily: https://tavily.com/
- OpenAI: https://platform.openai.com/api-keys
- Anthropic: https://console.anthropic.com/

## Usage

### Option 1: Web Interface (Recommended)

1. Start the backend server:
```bash
python main.py backend
```

2. In a new terminal, start the frontend:
```bash
python main.py frontend
```

3. Open your browser to: http://localhost:8501

### Option 2: Command Line

Quick research:
```bash
python main.py research --topic "Latest advances in multimodal AI" --mode quick
```

Comprehensive research:
```bash
python main.py research --topic "Quantum computing applications" --mode full
```

### Option 3: API

Start the backend:
```bash
python main.py backend
```

Make API requests:
```bash
curl -X POST http://localhost:8000/api/research \
  -H "Content-Type: application/json" \
  -d '{"topic": "AI in healthcare", "mode": "quick"}'
```

## API Endpoints

### Research
- `POST /api/research` - Conduct research
- `POST /api/research/async` - Start research in background

### RAG
- `POST /api/query` - Query vector database
- `POST /api/index` - Index documents
- `DELETE /api/index` - Clear index

### Status
- `GET /api/status` - Get system status
- `GET /health` - Health check

## Configuration

Edit `config/settings.py` or `.env` file:

```env
# LLM Configuration
DEFAULT_LLM_PROVIDER=google
DEFAULT_MODEL=gemini-1.5-pro
TEMPERATURE=0.7

# RAG Configuration
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
TOP_K_RESULTS=5

# Agent Configuration
MAX_ITERATIONS=10
AGENT_TIMEOUT=300
```

## Project Structure

```
autonomous-research-assistant/
├── agents/              # AI agents
│   ├── planner_agent.py
│   ├── search_agent.py
│   ├── reader_agent.py
│   ├── fact_checker_agent.py
│   └── report_agent.py
├── app/                 # Frontend
│   ├── streamlit_app.py
│   └── ui_components.py
├── backend/             # API server
│   ├── main.py
│   └── routes.py
├── config/              # Configuration
│   ├── settings.py
│   └── llm_config.py
├── crew/                # CrewAI orchestration
│   └── research_crew.py
├── mcp/                 # Model Context Protocol
│   ├── mcp_server.py
│   └── tool_registry.py
├── rag/                 # RAG system
│   ├── embeddings.py
│   ├── document_loader.py
│   ├── vector_store.py
│   └── retriever.py
├── tools/               # External tools
│   ├── web_search.py
│   ├── arxiv_search.py
│   ├── pdf_reader.py
│   └── wiki_tool.py
├── utils/               # Utilities
│   ├── logger.py
│   └── helpers.py
├── .env                 # Environment variables
├── requirements.txt     # Dependencies
└── main.py             # Entry point
```

## How It Works

1. **User Input**: User enters research topic through web UI or API
2. **Planning**: Planner agent creates research strategy
3. **Search**: Search agent finds relevant sources
4. **Processing**: Reader agent extracts and chunks content
5. **Indexing**: Documents stored in ChromaDB vector database
6. **Verification**: Fact checker validates information
7. **Report**: Report writer generates comprehensive report using RAG
8. **Output**: User receives formatted research report

## Technologies

- **CrewAI**: Multi-agent orchestration
- **LangChain**: Document processing and RAG
- **ChromaDB**: Vector database
- **FastAPI**: Backend API
- **Streamlit**: Web interface
- **OpenAI/Anthropic**: LLM providers
- **Tavily**: Web search
- **Arxiv**: Academic papers

## Development

Run tests:
```bash
pytest
```

Format code:
```bash
black .
ruff check .
```

## Troubleshooting

**Backend won't start:**
- Check if port 8000 is available
- Verify API keys in .env file
- Check logs in `logs/` directory

**Frontend shows "Backend Offline":**
- Ensure backend is running
- Check backend URL in settings

**Research fails:**
- Verify API keys are valid
- Check internet connection
- Review logs for specific errors

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License

## Support

For issues and questions:
- Open an issue on GitHub
- Check documentation
- Review logs in `logs/` directory

## Roadmap

- [ ] Support for more LLM providers
- [ ] PDF upload and analysis
- [ ] Export reports to multiple formats
- [ ] Research history and caching
- [ ] Multi-language support
- [ ] Advanced visualization
- [ ] Collaborative research sessions

---

Built with CrewAI, LangChain, and ChromaDB
