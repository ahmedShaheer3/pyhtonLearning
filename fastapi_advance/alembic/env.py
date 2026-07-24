from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context

# ── import your app's metadata and settings ──
from app.config import settings
from app.users.models import User  # noqa: F401
# import EVERY model file here so SQLModel.metadata knows about all tables
# when you add a new model (e.g. posts/models.py), add an import here too
# noqa: F401 tells linters "yes I know this import looks unused, it's intentional"

from sqlmodel import SQLModel
# SQLModel.metadata is the registry of all table models
# Alembic reads it to compare "what the code says" vs "what the DB has"

# this is the Alembic Config object — reads alembic.ini
config = context.config

# set the DB URL from your .env (via pydantic settings)
# overrides the empty sqlalchemy.url in alembic.ini
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

# set up Python logging from alembic.ini's [loggers] section
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# this is what Alembic compares against the live DB
target_metadata = SQLModel.metadata


def run_migrations_offline() -> None:
    # "offline" mode — generates SQL without connecting to the DB
    # useful for generating migration SQL to review before running
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    # "online" mode — connects to the DB and runs migrations directly
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
        # NullPool = don't keep connections open after migration finishes
    )
    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()