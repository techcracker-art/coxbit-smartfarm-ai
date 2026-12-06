# Database design — first development milestone

The initial relational model is implemented with SQLAlchemy in `backend/app/models.py`.

## Entities

- **Farmer**: a person using the farmer workflow.
- **Farm**: a farm owned by a farmer.
- **Field**: a plot within a farm, with crop and growing-context details.
- **CropObservation**: a dated field observation, symptoms, notes and optional image reference.

## Relationships

`Farmer 1 → many Farms 1 → many Fields 1 → many CropObservations`

## Local development and PostgreSQL

For a quick local start, the API defaults to SQLite and creates `smartfarm_dev.db` in the backend working directory. To use PostgreSQL, set `DATABASE_URL` to a PostgreSQL SQLAlchemy URL and install the PostgreSQL driver listed in `backend/requirements.txt`.

This scaffold uses SQLAlchemy `create_all` for development convenience. Before production or shared field trials, introduce Alembic migrations, authentication, authorization, backups, retention rules and consent controls.

Do not store identifiable farmer data, real phone numbers or private crop images in this Git repository.
