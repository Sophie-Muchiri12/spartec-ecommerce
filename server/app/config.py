import os
from functools import lru_cache

from dotenv import load_dotenv

load_dotenv()


class Settings:
    '''
    Settings for the application.
    Attributes:
        db_name: The name of the database.
        db_user: The username for the database.
        db_password: The password for the database.
        db_host: The host of the database.
        db_port: The port of the database.
        secret_key: The secret key for the application.
        access_token_expire_minutes: The expiration time for the access token.

        whats the use of the secret key? used to verify JWT tokens
        as for access token expire minutes, it is the time after which the access token will expire.
        it is used to prevent the access token from being used after it has expired
    '''
    db_name: str = os.getenv("DB_NAME", "sparctec_ecommerce")
    db_user: str = os.getenv("DB_USER", "root")
    db_password: str = os.getenv("DB_PASSWORD", "")
    db_host: str = os.getenv("DB_HOST", "localhost")
    db_port: int = int(os.getenv("DB_PORT", "3306"))
    secret_key: str = os.getenv("SECRET_KEY", "dev-secret-change-in-production")
    access_token_expire_minutes: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))

    @property
    def database_url(self) -> str:
        return (
            f"mysql+pymysql://{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}"
        )
        
    '''
    The database URL is used to connect to the database. which is the mysql database
    It is a string that contains the database name, username, password, host, and port.
    It is used to connect to the database.
    '''

@lru_cache
def get_settings() -> Settings:
    return Settings()

    '''
    The get_settings function is used to get the settings for the application.
    It is a cache function that is used to cache the settings for the application.
    It is used to get the settings for the application. it is a decorator that is used to cache the settings for the application.
    '''
