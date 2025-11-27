from langchain_core.tools import tool
import json
import logging
from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.DEBUG, format="%(asctime)s - %(levelname)s - %(message)s"
)

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "").strip()

# Initialize Tavily client
if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY is required for investment analysis. Please add it to your .env file.")

tavily_client = TavilyClient(api_key=TAVILY_API_KEY)

def web_search(query: str, max_results: int = 5):
    """Unified web search function using Tavily."""
    try:
        return tavily_client.search(query, max_results=max_results)
    except Exception as e:
        logging.error(f"Search error: {str(e)}")
        return {"error": str(e)}


@tool
def search_market_news(query: str) -> str:
    """Search for recent market news, trends, and sentiment across global markets.
    Use this for general market updates, index movements, and broad market sentiment."""
    logging.info(f"[TOOL] Searching market news for: {query}")
    try:
        search_query = f"{query} stock market news trends latest 2024 2025"
        results = web_search(search_query, max_results=5)
        
        return json.dumps({
            "query": query,
            "search_query": search_query,
            "results": results
        }, indent=2)
    except Exception as e:
        logging.exception("Exception in search_market_news")
        return json.dumps({"error": str(e)})


@tool
def search_economic_indicators(query: str) -> str:
    """Search for economic data, indicators, and policy updates.
    Covers GDP, inflation (CPI/PPI), unemployment, interest rates, central bank policy, etc."""
    logging.info(f"[TOOL] Searching economic indicators for: {query}")
    try:
        search_query = f"{query} economic indicators data latest 2024 2025 fed policy inflation"
        results = web_search(search_query, max_results=5)
        
        return json.dumps({
            "query": query,
            "search_query": search_query,
            "results": results
        }, indent=2)
    except Exception as e:
        logging.exception("Exception in search_economic_indicators")
        return json.dumps({"error": str(e)})


@tool
def search_sector_analysis(sector: str) -> str:
    """Search for sector-specific trends, performance, and opportunities.
    Use for technology, healthcare, energy, financials, consumer, industrials, etc."""
    logging.info(f"[TOOL] Searching sector analysis for: {sector}")
    try:
        search_query = f"{sector} sector analysis performance trends outlook 2024 2025 investment opportunities"
        results = web_search(search_query, max_results=5)
        
        return json.dumps({
            "sector": sector,
            "search_query": search_query,
            "results": results
        }, indent=2)
    except Exception as e:
        logging.exception("Exception in search_sector_analysis")
        return json.dumps({"error": str(e)})


@tool
def search_investment_trends(topic: str) -> str:
    """Search for emerging investment trends, asset class performance, and market forecasts.
    Use for themes like AI, clean energy, emerging markets, crypto, bonds, commodities, etc."""
    logging.info(f"[TOOL] Searching investment trends for: {topic}")
    try:
        search_query = f"{topic} investment trends opportunities forecast 2024 2025 asset allocation"
        results = web_search(search_query, max_results=5)
        
        return json.dumps({
            "topic": topic,
            "search_query": search_query,
            "results": results
        }, indent=2)
    except Exception as e:
        logging.exception("Exception in search_investment_trends")
        return json.dumps({"error": str(e)})


@tool
def analyze_market_sentiment(query: str) -> str:
    """Analyze current market sentiment and investor behavior patterns.
    Use for risk appetite, fear/greed indicators, positioning, flows, volatility measures."""
    logging.info(f"[TOOL] Analyzing market sentiment for: {query}")
    try:
        search_query = f"{query} market sentiment investor positioning fear greed VIX risk appetite latest"
        results = web_search(search_query, max_results=5)
        
        return json.dumps({
            "query": query,
            "search_query": search_query,
            "results": results
        }, indent=2)
    except Exception as e:
        logging.exception("Exception in analyze_market_sentiment")
        return json.dumps({"error": str(e)})