from sqlalchemy import Engine
from sqlmodel import create_engine

# ensure the models are imported before the create_db_and_tables() method runs


def create_database_engine(url: str, debug: bool = False) -> Engine:
    return create_engine(
        url,
        echo=debug,
        pool_pre_ping=True,
    )

