from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # DeepSeek configuration
    deepseek_api_key: str = Field(
        "sk-531f32bd0dc34bcca522fcc961fbcde8",
        description="DeepSeek API key, override via environment variable DEEPSEEK_API_KEY",
        alias="DEEPSEEK_API_KEY",
    )
    deepseek_api_base: str = Field(
        "https://api.deepseek.com",
        description="DeepSeek API base URL",
    )
    deepseek_model: str = Field(
        "deepseek-chat",
        description="Default DeepSeek chat model",
    )

    # MySQL placeholders
    mysql_host: str = "localhost"
    mysql_port: int = 3306
    mysql_user: str = "root"
    mysql_password: str = "password"
    mysql_db: str = "boka_assistant"

    # Milvus placeholders
    milvus_host: str = "localhost"
    milvus_port: str = "19530"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        populate_by_name = True


settings = Settings()

