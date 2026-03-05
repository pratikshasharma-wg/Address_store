from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "sqlite:///./address_book.db"
    app_name: str = "Address Book API"

    class Config:
        env_file = ".env"  # optional, override with env vars if needed


settings = Settings()
