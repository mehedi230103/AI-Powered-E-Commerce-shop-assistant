from __future__ import annotations

from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, inspect, pool, text

from app.core.config import get_settings
from app.db.base import Base
import app.models  # noqa: F401 — registers every persistent table model

config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

settings = get_settings()
database_url = settings.database_url.get_secret_value()
config.set_main_option("sqlalchemy.url", database_url.replace("%", "%%"))

target_metadata = Base.metadata


def include_object(object_, name, type_, reflected, compare_to):  # noqa: ANN001
    """Restrict application migrations to the public application schema.

    The Alembic version table is managed by Alembic itself. The inventory
    availability view is intentionally absent from Base.metadata and is
    verified separately by the live-schema checker.
    """
    if type_ == "table" and name == "alembic_version":
        return False
    if getattr(object_, "schema", None) not in (None, "public"):
        return False
    return True


def migration_options() -> dict[str, object]:
    return {
        "target_metadata": target_metadata,
        "include_schemas": False,
        "include_object": include_object,
        "compare_type": True,
        "compare_server_default": True,
        "version_table": "alembic_version",
        "version_table_schema": "public",
    }


def run_migrations_offline() -> None:
    context.configure(
        url=database_url,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        **migration_options(),
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}) or {},
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.begin() as connection:
        # Alembic's default version column is VARCHAR(32), but several of this
        # project's revision identifiers are longer. Widen existing version
        # tables before an upgrade; do not alter anything for read-only commands.
        command = getattr(getattr(config, "cmd_opts", None), "cmd", None)
        if command and command[0].__name__ == "upgrade":
            inspector = inspect(connection)
            if inspector.has_table("alembic_version", schema="public"):
                columns = inspector.get_columns("alembic_version", schema="public")
                version = next(c for c in columns if c["name"] == "version_num")
                length = getattr(version["type"], "length", None)
                if length is not None and length < 128:
                    connection.execute(text(
                        "ALTER TABLE public.alembic_version ALTER COLUMN version_num TYPE VARCHAR(128)"
                    ))
        context.configure(connection=connection, **migration_options())
        with context.begin_transaction():
            context.run_migrations()
    connectable.dispose()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
