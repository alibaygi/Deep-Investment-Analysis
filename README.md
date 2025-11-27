# Deep Investment Analysis 📈

An AI-powered investment analysis platform featuring comprehensive market analysis, economic indicators, and trend forecasting using advanced multi-agent architecture.

## ✨ Features

- **Multi-Agent Analysis**: Specialized agents for market analysis, economic indicators, and sector research
- **Modern UI**: Clean, minimalistic fintech-inspired interface built with React + TailwindCSS
- **Real-time Data**: Integration with financial APIs for live market data
- **Web Search**: Tavily integration for news, trends, and market sentiment
- **Flexible Models**: Support for OpenAI and local models
- **FastAPI Backend**: High-performance REST API

## 🚀 Quick Start

### Prerequisites

- Python 3.13+
- Node.js 18+ and npm
- OpenAI API key (or local model setup)
- Tavily API key for enhanced research

### Installation

1. **Set up Python environment:**
```bash
python -m venv .venv

# On Windows
.venv\Scripts\activate

# On macOS/Linux
source .venv/bin/activate
```

2. **Install Python dependencies:**
```bash
pip install -e .
```

3. **Install frontend dependencies:**
```bash
cd frontend
npm install
cd ..
```

4. **Configure environment variables:**

Create a `.env` file in the project root:
```env
# OpenAI Configuration
OPENAI_API_KEY=your_openai_key_here
OPENAI_MODEL=gpt-4o-mini

# Web Search (Required)
TAVILY_API_KEY=your_tavily_api_key_here

# Server Configuration
DEFAULT_MODEL_PROVIDER=openai
API_PORT=8000
RECURSION_LIMIT=30
```

### Running the Application

You need to run both the backend and frontend servers:

**Terminal 1 - Backend (FastAPI):**
```bash
# Make sure you're in the project root with venv activated
python server.py
```

The API will start at `http://localhost:8000`

**Terminal 2 - Frontend (React):**
```bash
cd frontend
npm run dev
```

The UI will be available at `http://localhost:5173`

## 🎯 Usage

1. Open your browser and navigate to `http://localhost:5173`
2. Enter your investment research query
3. Select your preferred model provider (OpenAI or your local model)
4. Click "Run Analysis" and wait for the multi-agent system to generate your report

### Example Queries

- `Analyze current market conditions and economic outlook for Q4 2025`
- `What are the key trends in the technology sector?`
- `Assess inflation trends and their impact on equity markets`
- `Compare emerging markets vs developed markets outlook`
- `Analyze Fed policy impact on fixed income investments`

## 🏗️ Architecture

### Backend (FastAPI)

- **`server.py`**: FastAPI application with REST endpoints
- **`tools.py`**: Market data retrieval and search tools
- **`instructions.md`**: Core agent instructions
- **`subagents.json`**: Sub-agent configurations

### Frontend (React + Vite)

- **Modern Tech Stack**: React 18, Vite, TailwindCSS
- **Components**: Single-page app with real-time API integration
- **Styling**: Custom fintech-inspired design system

### Multi-Agent System

1. **Market Analyst**: Market conditions, trends, sentiment analysis
2. **Economic Analyst**: Economic indicators, monetary policy, inflation/growth
3. **Sector Specialist**: Sector-specific trends, opportunities, risks

## 📡 API Endpoints

### `GET /api/status`

Returns current configuration status

### `POST /api/analyze`

Runs investment analysis

**Request:**
```json
{
  "query": "Analyze current market conditions",
  "model_provider": "openai"
}
```

**Response:**
```json
{
  "status": "success",
  "report": "# Investment Analysis Report\n\n..."
}
```

## 🐛 Troubleshooting

**Backend won't start:**
- Check Python dependencies: `pip install -e .`
- Verify `.env` file exists with `OPENAI_API_KEY` and `TAVILY_API_KEY`

**Frontend shows connection error:**
- Ensure backend is running on port 8000
- Check CORS settings in `server.py`

**No search results:**
- Verify Tavily API key in `.env`
- Check API key validity at tavily.com

## 🚨 Disclaimer

This project is developed solely for educational and experimental purposes. It should not be considered financial advice or used as a basis for investment decisions. Always conduct your own research or consult a certified financial advisor before making any trading or investment choices.

## 📄 License

MIT License

---

**Made with ❤️ for intelligent investment analysis**