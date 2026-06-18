import os

from app.llm.ollama_cloud import OllamaCloudChat
from dotenv import load_dotenv
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


# Agent models
models = {
    "learn": OllamaCloudChat(model_name="gpt-oss:120b"),
    "codegen": OllamaCloudChat(model_name="gpt-oss:120b"),
    "analyze": OllamaCloudChat(model_name="gpt-oss:120b"),
}


def agent_model(task) -> BaseChatModel:
    return models[task]


# Routing models
def primary_routing_model() -> BaseChatModel:
    # Primary router: gpt-oss:20b on Ollama Cloud
    return OllamaCloudChat(model_name="gpt-oss:20b")


def fallback_routing_model() -> BaseChatModel:
    # Fallback router: Gemini Flash Lite if gpt-oss fails
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-lite",
        google_api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0,
    )
