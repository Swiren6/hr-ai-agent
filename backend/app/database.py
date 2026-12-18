
from app.config import settings
from collections.abc import Iterator

from sqlalchemy import URL, create_engine
from sqlalchemy.orm import Session

url = URL.create(
    drivername="postgresql+psycopg",
    username=settings.postgres_user,
    password=settings.postgres_password,
    host=settings.postgres_host,
    port=settings.postgres_port,
    database=settings.postgres_db,
)

engine = create_engine(url, pool_pre_ping=True, connect_args={"connect_timeout": 3})

def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        yield session

