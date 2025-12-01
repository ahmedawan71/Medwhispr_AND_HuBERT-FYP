# from logging.config import fileConfig

# from sqlalchemy import engine_from_config
# from sqlalchemy import pool

# from alembic import context

# # this is the Alembic Config object, which provides
# # access to the values within the .ini file in use.
# config = context.config

# # Interpret the config file for Python logging.
# # This line sets up loggers basically.
# if config.config_file_name is not None:
#     fileConfig(config.config_file_name)

# # add your model's MetaData object here
# # for 'autogenerate' support
# # from myapp import mymodel
# # target_metadata = mymodel.Base.metadata
# target_metadata = None

# # other values from the config, defined by the needs of env.py,
# # can be acquired:
# # my_important_option = config.get_main_option("my_important_option")
# # ... etc.


# def run_migrations_offline() -> None:
#     """Run migrations in 'offline' mode.

#     This configures the context with just a URL
#     and not an Engine, though an Engine is acceptable
#     here as well.  By skipping the Engine creation
#     we don't even need a DBAPI to be available.

#     Calls to context.execute() here emit the given string to the
#     script output.

#     """
#     url = config.get_main_option("sqlalchemy.url")
#     context.configure(
#         url=url,
#         target_metadata=target_metadata,
#         literal_binds=True,
#         dialect_opts={"paramstyle": "named"},
#     )

#     with context.begin_transaction():
#         context.run_migrations()


# def run_migrations_online() -> None:
#     """Run migrations in 'online' mode.

#     In this scenario we need to create an Engine
#     and associate a connection with the context.

#     """
#     connectable = engine_from_config(
#         config.get_section(config.config_ini_section, {}),
#         prefix="sqlalchemy.",
#         poolclass=pool.NullPool,
#     )

#     with connectable.connect() as connection:
#         context.configure(
#             connection=connection, target_metadata=target_metadata
#         )

#         with context.begin_transaction():
#             context.run_migrations()


# if context.is_offline_mode():
#     run_migrations_offline()
# else:
#     run_migrations_online()



# from logging.config import fileConfig
# from sqlalchemy import pool
# from sqlalchemy.ext.asyncio import async_engine_from_config
# from alembic import context

# from backend_app.db.models import Base
# from backend_app.config import Config  # loads DATABASE_URL from .env

# # this is the Alembic Config object
# config = context.config

# # Load .env DATABASE_URL into alembic config
# config.set_main_option("sqlalchemy.url", Config.DATABASE_URL)

# # Setup logging
# if config.config_file_name is not None:
#     fileConfig(config.config_file_name)

# # Target metadata for 'autogenerate' support
# target_metadata = Base.metadata


# def run_migrations_offline() -> None:
#     """Run migrations in 'offline' mode."""
#     url = config.get_main_option("sqlalchemy.url")
#     context.configure(
#         url=url,
#         target_metadata=target_metadata,
#         literal_binds=True,
#         dialect_opts={"paramstyle": "named"},
#     )

#     with context.begin_transaction():
#         context.run_migrations()


# async def run_migrations_online() -> None:
#     """Run migrations in 'online' mode."""
#     connectable = async_engine_from_config(
#         config.get_section(config.config_ini_section, {}),
#         prefix="sqlalchemy.",
#         poolclass=pool.NullPool,
#     )

#     async with connectable.connect() as connection:
#         await connection.run_sync(
#             lambda conn: context.configure(connection=conn, target_metadata=target_metadata)
#         )
#         await connection.run_sync(lambda conn: context.run_migrations())


# if context.is_offline_mode():
#     run_migrations_offline()
# else:
#     import asyncio
#     asyncio.run(run_migrations_online())









# from logging.config import fileConfig
# from sqlalchemy import pool
# from sqlalchemy.ext.asyncio import async_engine_from_config
# from alembic import context

# from backend_app.db.models import Base
# from backend_app.config import Config  # <-- your Pydantic settings

# # Alembic Config object
# config = context.config
# database_url_pydantic = Config.DATABASE_URL

# # Interpret the config file for Python logging.
# if config.config_file_name is not None:
#     fileConfig(config.config_file_name)

# # Load DB URL from your Config instead of alembic.ini
# database_url = database_url_pydantic
# config.set_main_option("sqlalchemy.url", database_url)

# # Target metadata for autogenerate
# target_metadata = Base.metadata


# def run_migrations_offline() -> None:
#     """Run migrations in 'offline' mode."""
#     url = config.get_main_option("sqlalchemy.url")
#     context.configure(
#         url=url,
#         target_metadata=target_metadata,
#         literal_binds=True,
#         dialect_opts={"paramstyle": "named"},
#     )

#     with context.begin_transaction():
#         context.run_migrations()


# async def run_migrations_online() -> None:
#     """Run migrations in 'online' mode."""
#     connectable = async_engine_from_config(
#         config.get_section(config.config_ini_section, {}),
#         prefix="sqlalchemy.",
#         poolclass=pool.NullPool,
#     )

#     async with connectable.connect() as connection:
#         await connection.run_sync(
#             lambda conn: context.configure(connection=conn, target_metadata=target_metadata)
#         )
#         await connection.run_sync(lambda conn: context.run_migrations())


# if context.is_offline_mode():
#     run_migrations_offline()
# else:
#     import asyncio
#     asyncio.run(run_migrations_online())



import asyncio
from logging.config import fileConfig

from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config

from alembic import context

# -- SQLModel/SQLAlchemy metadata import
from backend_app.db.models import Base
from backend_app.config import Config

# Accept a schema override via CLI: -x schema=<schema_name>
schema_arg = context.get_x_argument(as_dictionary=True).get("schema", None)

# Database URL
database_url = Config.DATABASE_URL

# Alembic Config object
config = context.config
config.set_main_option("sqlalchemy.url", database_url)

# Logging setup
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Metadata for autogeneration
target_metadata = Base.metadata


def include_object(obj, name, type_, reflected, compare_to):
    """
    Only include tables matching the provided schema (if any).
    Always include non-table objects (indexes, FKs, etc.)
    """
    if type_ == "table" and schema_arg is not None:
        return obj.schema == schema_arg
    return True


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        include_schemas=True,
        include_object=include_object,
        version_table_schema=schema_arg,
        postgresql_include_search_path=schema_arg,
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    """Helper for running migrations in 'online' mode."""
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        include_schemas=True,
        include_object=include_object,
        # version_table_schema=schema_arg,
        # postgresql_include_search_path=schema_arg,
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """Create an async engine and run migrations."""
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    asyncio.run(run_async_migrations())


# Determine mode
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
