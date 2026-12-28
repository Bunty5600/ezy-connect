# Database Design

No product database models or migrations are part of the initial foundation.
The backend defines a SQLAlchemy 2.x declarative base and a PostgreSQL engine
configured through `DATABASE_URL`. Alembic is included as a dependency for
future schema migrations.

Initial local infrastructure uses PostgreSQL database `ezy_connect`. Data
entities and relationships should be designed in a later milestone alongside
the product requirements that depend on them.
