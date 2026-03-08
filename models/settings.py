#
#  Import LIBRARIES
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

# from pydantic import PostgresDsn
#  Import FILES
#  ______________________
#
#


class DatabaseSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")  # (env_prefix='DB_')

    hostname: str = "localhost"
    database: str
    username: str = "postgres"
    password: SecretStr
    port: str = "5432"

    # url: PostgresDsn = PostgresDsn('postgresql://localhost:5432/db')
    # max_connections: int = 10
    # debug: bool = False


db_settings = DatabaseSettings()  # type: ignore
