from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    # Application
    APP_NAME: str
    APP_VERSION: str

    # Database
    DATABASE_URL: str
    DB_SCHEMA: str

    # JWT
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    # Qdrant
    QDRANT_HOST: str
    QDRANT_PORT: int

    # Redis
    REDIS_HOST: str
    REDIS_PORT: int

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()