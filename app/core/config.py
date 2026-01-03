from pydantic import BaseSettings

class Settings(BaseSettings):
    mysql_dsn: str = "mysql+aiomysql://user:password@localhost:3306/appdb"
    redis_url: str = "redis://localhost:6379/0"
    kafka_bootstrap: str = "localhost:9092"

settings = Settings()