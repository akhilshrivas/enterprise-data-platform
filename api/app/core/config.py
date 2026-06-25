from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Application Settings
    APP_NAME: str = "Enterprise Data Platform API"
    APP_VERSION: str = "1.0.0"
    SECRET_KEY: str
    
    # Keep DEBUG for main.py logging toggle compatibility
    DEBUG: bool = False

    # Database
    DATABASE_URL: str

    # Redis Configuration
    REDIS_URL: str

    # Kafka Configuration
    KAFKA_BOOTSTRAP_SERVERS: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()
