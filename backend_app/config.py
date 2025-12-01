from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # DATABASE_URL: str
    # ECHO: bool
    # JWT_SECRET: str
    # JWT_ALGORITHM: str
    # REDIS_HOST: str
    # REDIS_PORT: int
    # REDIS_USERNAME: str
    # REDIS_PASSWORD: str
    # GOOGLE_CLIENT_ID:str
    # SWAGGER_USERNAME:str
    # SWAGGER_PASS:str
    # SWAGGER_SECRET_KEY:str
    # BYPASS_STRING: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra='ignore'
    )


Config = Settings()
