from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr





class Settings(BaseSettings):
    LOGS_DIR: str = '/logs'
    MISTRAL_API_KEY: SecretStr
    TAVILY_API_KEY: SecretStr
    HF_TOKEN: SecretStr
    GROQ_API_KEY: SecretStr


    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        extra = 'ignore'
    )


settings = Settings()