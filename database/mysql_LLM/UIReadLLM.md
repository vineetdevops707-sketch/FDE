# LLM Database UI

## Overview

This project provides a small web UI for asking natural-language questions about records in the MySQL `student_db` database. It uses FastAPI for the backend and Groq to generate answers.

The UI is read-only. It does not add, update, or delete database records.

## Supported tables

Both tables are in `student_db`:

| UI option | Table | Columns sent to Groq |
| --- | --- | --- |
| Users | `student_db.users` | `id`, `username` |
| Students | `student_db.students` | `id`, `name`, `age`, `course` |

The users query deliberately excludes the password column.

## How a question is answered

1. Select **Users** or **Students** and enter a question.
2. The browser sends the selected table and question to `POST /api/ask`.
3. FastAPI reads the approved columns from the selected MySQL table.
4. The rows and question are sent to Groq using `openai/gpt-oss-120b`.
5. The generated answer is displayed in the UI.

At most 500 rows are sent per request. If the selected table contains more than 500 rows, the API returns an error instead of silently truncating the data. The selected records are sent to Groq, so use only data that is appropriate to share with that service.

## Configuration

Create `database/mysql_LLM/.env` with your own local credentials. Do not commit this file or share its contents:

```env
GROQ_API_KEY=your_groq_api_key
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password
MYSQL_USERS_DATABASE=student_db
MYSQL_STUDENTS_DATABASE=student_db
```

The `.env` file is Git-ignored. `.env.example` contains placeholders only.

## Install and run

From PowerShell:

```powershell
& 'C:\Users\vinee\OneDrive\Documents\FDE\.venv\Scripts\python.exe' -m pip install -r 'C:\Users\vinee\OneDrive\Documents\FDE\database\mysql_LLM\requirements.txt'

Set-Location 'C:\Users\vinee\OneDrive\Documents\FDE\database\mysql_LLM'
& 'C:\Users\vinee\OneDrive\Documents\FDE\.venv\Scripts\python.exe' -m uvicorn app:app --reload --host 127.0.0.1 --port 8001
```

Keep the server running and open <http://127.0.0.1:8001/>.
