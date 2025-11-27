# server.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from deepagents import create_deep_agent
from langchain_openai import ChatOpenAI
import logging
import json
import os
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
RECURSION_LIMIT = int(os.getenv("RECURSION_LIMIT", "30"))

## === Load Instructions ===
with open("instructions.md", "r") as f:
    CORE_INSTRUCTIONS = f.read()

## === Load Sub Agents ===
with open("subagents.json", "r") as f:
    subagents_config = json.load(f)

market_analyst = subagents_config["market_analyst"]
economic_analyst = subagents_config["economic_analyst"]
sector_specialist = subagents_config["sector_specialist"]

# === Tools ===
tools = [
    search_market_news,
    search_economic_indicators,
    search_sector_analysis,
    search_investment_trends,
    analyze_market_sentiment
]

subagents = [market_analyst, economic_analyst, sector_specialist]

# === FastAPI App ===
app = FastAPI(title="Deep Investment Analysis API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalysisRequest(BaseModel):
    query: str
    model_provider: str = "openai"

class AnalysisResponse(BaseModel):
    status: str
    report: str

class StatusResponse(BaseModel):
    search_enabled: bool
    search_provider: str
    default_model: str

@app.get("/")
async def root():
    return {"message": "Deep Investment Analysis API", "status": "running"}

@app.get("/api/status", response_model=StatusResponse)
async def get_status():
    """Get current configuration status"""
    return StatusResponse(
        search_enabled=True,
        search_provider="tavily",
        default_model=DEFAULT_MODEL_PROVIDER
    )

@app.post("/api/analyze", response_model=AnalysisResponse)
async def run_analysis(request: AnalysisRequest):
    """Run investment analysis"""
    try:
        logging.info(f"[API] Analysis request: {request.query}")
        logging.info(f"[API] Model provider: {request.model_provider}")

        # Create model based on selection
        if request.model_provider == "local model":
            # Placeholder for local model config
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

        # Create agent with selected model
        agent = create_deep_agent(
            model=selected_model,
            tools=tools,
            system_prompt=CORE_INSTRUCTIONS,
            subagents=subagents,
        ).with_config({"recursion_limit": RECURSION_LIMIT})

        result = agent.invoke(
            {"messages": [{"role": "user", "content": request.query}]},
            {"recursion_limit": RECURSION_LIMIT}
        )

        logging.debug(f"[API] Full result: {result}")

        messages = result.get("messages", [])
        output_text = ""

        if not messages:
            logging.warning("[API] No messages returned in result.")
            output_text = "Error: No response messages received."
        elif isinstance(messages[-1], dict):
            output_text = messages[-1].get("content", "")
        elif hasattr(messages[-1], "content"):
            output_text = messages[-1].content
        else:
            logging.error("[API] Unrecognized message format.")
            output_text = "Error: Invalid response message format."

        file_output = ""
        if "files" in result:
            file_output += "\n\n## Generated Analysis Files\n"
            for filename, content in result["files"].items():
                preview = content[:500] + "..." if len(content) > 500 else content
                file_output += f"\n### {filename}\n```\n{preview}\n```\n"

        return AnalysisResponse(
            status="success",
            report=output_text + file_output
        )

    except Exception as e:
        logging.exception("[API] Exception during analysis:")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("API_PORT", "8000"))
    uvicorn.run(app, host="0.0.0.0", port=port)
