Quick start from empty project

uv init

uv add fastapi\[standard\]

uv run fastapi dev main.py

(chat_gpt) quick guide how to use {% %} stuff in junja2 templates

decorator for handling exception

@app.exception_handler(ScarletteHTTPException)
def route_name(request: Request, exception: R)

running route as def 

brew install postgress
brew services restart postgres
psql postgres -c "CREATE USER bloguser WITH PASSWORD 'blogpass';"
createdb blog -O bloguser 
psql blog -U bloguser

uv add alembic
uv run alembic init -t async alembic
# file alembic.ini needs configuration

to create  migration: 
uv run alembic revision --autogenerate -m "Initial schema" 

to apply migration
uv run alembic upgrade head

to see where we are:
uv run alembic current

after changing the model run again 
uv run alembic revision --autogenerate -m "migration_name" 
uv run alembic upgrade head

\dt
\d posts
\d users

USE uv sync TO INSTALL ALL DEPENDENCIES FROM pyproject.toml