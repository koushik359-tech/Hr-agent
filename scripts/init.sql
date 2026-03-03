-- Seed data: a few existing employees so the system has something to work with
-- The actual table creation is handled by SQLAlchemy / Alembic

-- This file runs once when the postgres container is first created.
-- We keep it minimal; schema is managed by the app.

SELECT 'HR Agent database initialized' AS status;
