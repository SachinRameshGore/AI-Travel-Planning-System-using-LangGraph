from contextlib import contextmanager
from psycopg_pool import ConnectionPool
from langgraph.checkpoint.postgres import PostgresSaver
from backend.config import settings

@contextmanager
def get_checkpointer():
    if not settings.database_url:
        # Development fallback only. State is lost when the process restarts.
        from langgraph.checkpoint.memory import InMemorySaver
        yield InMemorySaver()
        return

    with ConnectionPool(
        conninfo=settings.database_url,
        min_size=1,
        max_size=5,
        kwargs={"autocommit": True, "prepare_threshold": 0},
        open=True,
    ) as pool:
        checkpointer = PostgresSaver(pool)
        # For production, run this once as a deployment/migration step rather
        # than racing setup() across multiple application replicas.
        checkpointer.setup()
        yield checkpointer
