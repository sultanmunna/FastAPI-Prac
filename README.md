# FastAPI Blog

A small FastAPI blog with server-rendered Jinja2 pages and a JSON API.
The project uses SQLite through SQLAlchemy for storage.

## Requirements

- Python 3.10 or newer
- PowerShell, when using the setup commands below

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

The app loads settings from `.env` in the project root. `SECRET_KEY` is
required because it is used to sign JWTs. Create a local value with:

```powershell
python -c "import secrets; from pathlib import Path; Path('.env').write_text('SECRET_KEY=' + secrets.token_hex(32))"
```

Start the development server from the project root:

```powershell
uvicorn app.main:app --reload
```

- Blog: <http://127.0.0.1:8000>
- Interactive API docs: <http://127.0.0.1:8000/docs>
- OpenAPI schema: <http://127.0.0.1:8000/openapi.json>

Tables are created on startup. Point `DATABASE_URL` at another SQLite file to
use a different database; it defaults to `blog.db` in the project root.

## Routes

### HTML pages

- `GET /` or `GET /posts` - all posts, newest first
- `GET /{post_id}` or `GET /posts/{post_id}` - one post (404 page if missing)
- `GET /users/{user_id}/posts` - one user's posts
- `/static` - CSS, JavaScript, icons, and web app manifest
- `/media` - uploaded profile pictures

### JSON API

- `POST /api/users` - create a user (`201`, `400` if username or email is taken)
- `GET /api/users/{user_id}` - one user
- `GET /api/users/{user_id}/posts` - one user's posts
- `PATCH /api/users/{user_id}` - update a user
- `DELETE /api/users/{user_id}` - delete a user (`204`)
- `GET /api/posts` - all posts, newest first
- `POST /api/posts` - create a post (`201`)
- `GET /api/posts/{post_id}` - one post
- `PUT /api/posts/{post_id}` - replace a post
- `PATCH /api/posts/{post_id}` - update a post
- `DELETE /api/posts/{post_id}` - delete a post (`204`)

Creating a post requires an existing `user_id`:

```json
{
  "user_id": 1,
  "title": "My first post",
  "content": "Hello from the FastAPI blog."
}
```

## Layout

```text
app/main.py        routes, templates, mounts
app/config.py      settings loaded from .env
app/database.py    engine, session factory, get_db dependency
app/models.py      User and Post tables
app/schemas.py     Pydantic request/response models
app/auth.py        password hashing and JWT helpers
app/utils.py       friendly_date, shared by schemas and the templates
app/routers/       users and posts routers
app/templates/     Jinja2 HTML templates
app/static/        CSS, JavaScript, icons
media/             uploaded profile pictures
tests/             pytest suite
```

## Tests

```powershell
.\.venv\Scripts\python.exe -m pytest tests -q
.\.venv\Scripts\ruff.exe check app tests
.\.venv\Scripts\ruff.exe format app tests
```

Tests set `DATABASE_URL` to a temp file before importing the app, so
`blog.db` is never touched.

## Notes

Authentication is not implemented in the API yet. `app/auth.py` contains
password hashing and JWT helpers, but there is no token endpoint.
`POST /api/users` requires an 8-character password, but the password is not
stored or used for authentication. Posts are created by passing an existing
`user_id`.
