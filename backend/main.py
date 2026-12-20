from contextlib import contextmanager
from backend.config import validate_settings
from backend.database.checkpointer import get_checkpointer
from backend.graph import build_graph

@contextmanager
def get_travel_graph():
    validate_settings()
    with get_checkpointer() as checkpointer:
        yield build_graph(checkpointer)
