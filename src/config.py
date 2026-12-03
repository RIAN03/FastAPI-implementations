from pydantic_settings import BaseSettings,SettingsConfigDict

class Settings(BaseSettings):
    
    # Application name
    app_name: str = (
        "production Streaming LLM API"
    )

    # Current environment
    environment: str = (
        "development"
    )

    api_key: str 

    llm_model: str = (
        "demo-model"
    )

    rate_limit: int=10
    rate_window_second: int=60

    # Load variables from .env file
    model_config = SettingsConfigDict(
        env_file=".env"
    )


settings=Settings()