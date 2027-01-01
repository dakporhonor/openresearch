from sqlalchemy import URL, Engine
from sqlmodel import create_engine


def create_database_engine(url: URL | str, debug: bool = False) -> Engine:
    return create_engine(
        url,
        echo=debug,
        pool_pre_ping=True,
    )
