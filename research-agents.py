# research-agents.py
from deepagents import create_deep_agent
from langchain_openai import ChatOpenAI
import logging
import json
import os
import inspect
from dotenv import load_dotenv
from tools import *

logging.basicConfig(
    level=logging.DEBUG, format="%(asctime)s - %(levelname)s - %(message)s"
)

# === Load Environment ===
load_dotenv()

## === Load Model Configs ===
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
DEFAULT_MODEL_PROVIDER = os.getenv("DEFAULT_MODEL_PROVIDER", "openai")
RECURSION_LIMIT = int(os.getenv("RECURSION_LIMIT", "25"))

# simple web-search env detection used by this module
WEB_SEARCH_TOOL_API_KEY = os.getenv("WEB_SEARCH_TOOL_API_KEY", "")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "")
web_search = bool(WEB_SEARCH_TOOL_API_KEY or TAVILY_API_KEY)

## === Load Instructions ===
with open("instructions.md", "r") as f:
    CORE_INSTRUCTIONS = f.read()

## === Load Sub Agents ===
with open("subagents.json", "r") as f:
    subagents_config = json.load(f)

fundamental_analyst = subagents_config["fundamental_analyst"]
technical_analyst = subagents_config["technical_analyst"]
risk_analyst = subagents_config["risk_analyst"]

def get_search_status() -> str:
    """Return a Markdown-formatted status message for web search setup."""
    status_msg = []

    if WEB_SEARCH_TOOL_API_KEY:
        status_msg.append("### 🔎 Web Search API Setup:\n")
        status_msg.append(f"**Current Status:** ✅ API Key detected\n\n")
    elif TAVILY_API_KEY:
        status_msg.append("### 🌐 Tavily Search API Setup:\n")
        status_msg.append(f"**Current Status:** ✅ API Key detected\n\n")
    else:
        status_msg.append(f"**Current Status:** ❌ No API Key in `.env`\n\n")
        status_msg.append("- Get your free API key at [Tavily](https://tavily.com/)\n")
        status_msg.append("- Add it to your `.env` file as:\n")
        status_msg.append("  ```env\n  WEB_SEARCH_TOOL_API_KEY=your_api_key_here\n  ```\n")

    return "".join(status_msg)

# === Tools ===
tools = [get_stock_price, get_financial_statements, get_technical_indicators]
if web_search:
    tools.extend([search_financial_news, search_market_trends])
else:
    logging.info("⚠️ No web search provider configured. Excluding search tools.")

subagents = [fundamental_analyst, technical_analyst, risk_analyst]

# === Runner ===
def run_stock_research(query: str, model_provider: str = DEFAULT_MODEL_PROVIDER):
    """Run the stock research agent and return the final message content with debug logging."""
    try:
        logging.info(f"[run_stock_research] Query received: {query}")
        logging.info(f"[run_stock_research] Model provider: {model_provider}")

        # Create model based on selection
        if model_provider == "local model":
            selected_model = ChatOpenAI(
                base_url="http://localhost:11434/v1",
                api_key="ollama",
                model="llama3",
                temperature=0
            )
        else:  # openai
            selected_model = ChatOpenAI(
                model=OPENAI_MODEL,
                api_key=OPENAI_API_KEY,
                temperature=0,
            )

        # Create agent with selected model — pass prompt as system_prompt (per library signature)
        agent = create_deep_agent(
            model=selected_model,
            tools=tools,
            system_prompt=CORE_INSTRUCTIONS,
            subagents=subagents,
        )

        # if agent supports .with_config preserve it
        if hasattr(agent, "with_config"):
            agent = agent.with_config({"recursion_limit": int(RECURSION_LIMIT)})

        logging.debug(f"[run_stock_research] Research Instructions:\n" + CORE_INSTRUCTIONS)
        logging.debug(f"[run_stock_research] Subagents:\n" + json.dumps(subagents, indent=2))

        result = agent.invoke({"messages": [{"role": "user", "content": query}]}, {"recursion_limit": int(RECURSION_LIMIT)})

        logging.debug(f"[run_stock_research] Full result: {result}")

        messages = result.get("messages", [])
        output_text = ""

        if not messages:
            logging.warning("[run_stock_research] No messages returned in result.")
            output_text = "Error: No response messages received."
        elif isinstance(messages[-1], dict):
            output_text = messages[-1].get("content", "")
            logging.debug(f"[run_stock_research] Output content from dict: {output_text}")
        elif hasattr(messages[-1], "content"):
            output_text = messages[-1].content
            logging.debug(f"[run_stock_research] Output content from object: {output_text}")
        else:
            logging.error("[run_stock_research] Unrecognized message format.")
            output_text = "Error: Invalid response message format."

        file_output = ""
        if "files" in result:
            file_output += "\n\n=== Generated Research Files ===\n"
            for filename, content in result["files"].items():
                preview = content[:500] + "..." if len(content) > 500 else content
                file_output += f"\n**{filename}**\n{preview}\n"
                logging.debug(f"[run_stock_research] File: {filename}, Preview: {preview[:100]}")

        return output_text + file_output
    except Exception as e:
        logging.exception("[run_stock_research] Exception during invocation:")
        return f"Error: {str(e)}"
