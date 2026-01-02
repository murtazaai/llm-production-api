from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    """Application configuration settings"""
    
    # API Settings
    APP_NAME: str = "LLM Production API"
    APP_VERSION: str = "1.0.0"
    API_PREFIX: str = "/api/v1"
    
    # OpenAI Settings
    OPENAI_API_KEY: str
    DEFAULT_MODEL: str = "gpt-3.5-turbo"
    MAX_TOKENS: int = 1000
    
    # Security
    API_KEY: str  # Simple API key for demo (use OAuth in real production)
    
    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = 20
    
    # CORS
    ALLOWED_ORIGINS: list = ["*"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True

@lru_cache()
def get_settings() -> Settings:
    """Cached settings instance"""
    return Settings()