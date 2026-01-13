from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "FastAPI Data API"
    env: str = "dev"
    database_url: str
    api_key: str

    class Config:
        env_file = ".env"


settings = Settings()
