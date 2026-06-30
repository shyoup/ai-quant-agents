from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    anthropic_api_key: str = ""
    litellm_master_key: str = ""
    langchain_api_key: str = ""
    langchain_project: str = "ai-quant-agents"
    langchain_tracing_v2: str = "true"
    redis_url: str = "redis://localhost:6379"
    chroma_host: str = "localhost"
    chroma_port: int = 8000
    exchange_api_key: str = ""
    exchange_api_secret: str = ""

    model_config = {"env_file": ".env"}


settings = Settings()
