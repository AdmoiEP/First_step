# Lab Assignment 8 - Docker Compose (Ubuntu)

This project is a complete example for Part 2:
- frontend + database
- add data
- view data with sorting
- delete data
- run everything with Docker Compose

## 1) Requirements for Ubuntu

Install Docker Engine and Docker Compose plugin:

```bash
sudo apt update
sudo apt install -y docker.io docker-compose-plugin || sudo apt install -y docker.io docker-compose-v2
sudo usermod -aG docker "$USER"
newgrp docker
docker --version
docker compose version
```

## 2) Start the app

From this folder (`lab8_compose_app`):

```bash
docker compose up --build -d
```

Services:
- Web app: http://localhost:8080
- phpMyAdmin: http://localhost:8000
- MySQL: localhost:3306

MySQL credentials:
- user: `labuser`
- password: `labpass`
- db: `lab8db`
- root password: `root`

## 3) Check lab requirements

1. Open `http://localhost:8080`.
2. Add several tasks.
3. Change sorting mode (Newest/Oldest/Title A-Z/Title Z-A).
4. Delete one or more tasks.
5. (Optional) open phpMyAdmin and show table `tasks`.

## 4) Stop and remove containers

```bash
docker compose down
```

To remove DB volume too:

```bash
docker compose down -v
```

## 5) Project structure

```text
lab8_compose_app/
  docker-compose.yml
  README.md
  2report-lines.md
  discussion-speech.txt
  app/
    Dockerfile
    requirements.txt
    app.py
    templates/
      index.html
```
