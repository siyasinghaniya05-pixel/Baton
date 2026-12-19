import os
import tempfile
from pathlib import Path
import pytest

# Use an isolated SQLite database for tests unless BATON_TEST_USE_POSTGRES=1
if os.getenv("BATON_TEST_USE_POSTGRES") != "1":
    _tmp_dir = tempfile.mkdtemp(prefix="baton_test_")
    _db_path = Path(_tmp_dir) / "test_baton.db"
    os.environ["DATABASE_URL"] = f"sqlite:///{_db_path.as_posix()}"

os.environ.setdefault("JWT_SECRET", "pytest-ephemeral-secret-key")

from app.database import Base, engine  # noqa: E402
import app.models  # noqa: E402, F401


@pytest.fixture(scope="session", autouse=True)
def setup_test_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)
