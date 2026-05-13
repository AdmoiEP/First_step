# 2report lines

1. The goal of this lab was to build a full web application with Docker Compose on Ubuntu.
2. I used three services: `app` (Flask frontend), `db` (MySQL 8.0), and `phpmyadmin`.
3. Containers are orchestrated by `docker-compose.yml` with ports 8080, 8000, and 3306.
4. The application automatically creates the `tasks` table in database `lab8db`.
5. The frontend supports adding records (title + details) through an HTML form.
6. All records are displayed in a table loaded directly from MySQL.
7. Sorting is implemented with four modes: newest, oldest, title A-Z, and title Z-A.
8. Each record has a delete button that removes the selected row from the database.
9. The system was tested by creating, sorting, and deleting multiple records successfully.
10. Docker Compose made deployment reproducible and easy to manage with one command.
