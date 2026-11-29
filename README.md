# Pulse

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
