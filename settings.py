import os

from dotenv import load_dotenv

load_dotenv()

# for postgresql, set DATABASE_URL in .env instead, e.g.:
# DATABASE_URL=postgresql+psycopg://user:password@localhost:5432/dbname
# (the postgresql+psycopg:// url works for both async app and sync alembic)
DEFAULT_DATABASE_URL = "sqlite:///./db.db"
DATABASE_URL = os.environ.get("DATABASE_URL", DEFAULT_DATABASE_URL)
