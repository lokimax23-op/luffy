# OwlsLives

A YouTube and Spotify inspired media app built with Django.

## Features

- Audio and video track uploads
- Search by title or artist
- Track detail player and view counts
- User accounts and comments
- Likes
- SQLite database

## Run with MySQL

Start MySQL with Docker:

```powershell
docker compose up -d mysql
```

Configure and migrate Django:

```powershell
$env:MYSQL_DATABASE="luffy_media"
$env:MYSQL_USER="root"
$env:MYSQL_PASSWORD="luffy_mysql_password"
$env:MYSQL_HOST="127.0.0.1"
$env:MYSQL_PORT="3306"
.venv\Scripts\python.exe manage.py migrate
.venv\Scripts\python.exe manage.py runserver
```

Open http://127.0.0.1:8000/

## Deploy on Render

1. Push this repository to GitHub or GitLab.
2. In Render, choose **New > Blueprint** and select the repository.
3. Render will read `render.yaml`, create a PostgreSQL database, and start the web service.
4. Set `DJANGO_ALLOWED_HOSTS` to the Render hostname only if needed; `RENDER_EXTERNAL_HOSTNAME` is detected automatically.

## Email verification

Signup requires a unique email address. Django creates an inactive account and sends a signed verification link valid for seven days.

For local development, email is printed in the terminal. To send real email, set:

- `EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend`
- `EMAIL_HOST`
- `EMAIL_PORT`
- `EMAIL_HOST_USER`
- `EMAIL_HOST_PASSWORD`
- `DEFAULT_FROM_EMAIL`
