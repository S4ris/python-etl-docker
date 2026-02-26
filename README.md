# 🐳 Python ETL Pipeline with Docker & PostgreSQL

Containerized ETL pipeline built with Python and Docker, including PostgreSQL database orchestration using Docker Compose.

---

## 🚀 Project Overview

This project demonstrates:

- Building a modular ETL pipeline in Python
- Connecting to a PostgreSQL database
- Containerizing the application with Docker
- Orchestrating services using Docker Compose
- Handling environment variables securely
- Implementing retry logic for database readiness
- Basic production-style validation of required environment variables

The goal of this project is to simulate a real-world DevOps-ready data pipeline setup.

---

## 🏗 Architecture

Services:

- **pipeline_app** – Python ETL application
- **pipeline_db** – PostgreSQL 15 database

Managed using:

- Docker
- Docker Compose

---

## 📂 Project Structure

```text
python_pipeline/
│
├── db/
│   └── connection.py
│
├── etl/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── config.py
├── main.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## ⚙️ Technologies Used

- Python 3.11
- PostgreSQL 15
- Docker
- Docker Compose
- psycopg2
- python-dotenv
- pandas

---

## 🐳 How to Run the Project

### 1️⃣ Clone the repository


git clone https://github.com/S4ris/python-etl-docker.git

cd python-etl-docker


### 2️⃣ Build and run containers


docker compose up --build


### 3️⃣ Expected Output

If everything works correctly, you should see:


Pipeline executed successfully.


---

## 🔐 Environment Variables

The application requires the following environment variables:

- `DB_HOST`
- `DB_NAME`
- `DB_USER`
- `DB_PASS`

The pipeline validates required variables before startup.

If a required variable is missing, the application will exit with a clear error message.

---

## 🧠 What This Project Demonstrates

- Infrastructure consistency across environments
- Containerized application deployment
- Service dependency handling
- Production-style environment validation
- Debugging and troubleshooting in Docker
- Git workflow with version control best practices

---

## 📈 Why Docker?

Docker ensures that:

- The application runs the same way on every machine
- No manual dependency installation is required
- The database and application can be started with a single command
- The environment is reproducible and portable

---

## 🔮 Future Improvements

- Add GitHub Actions CI pipeline
- Add automated tests
- Add logging configuration
- Add healthchecks in Docker Compose
- Deploy to Azure / cloud provider
- Add data volume persistence strategy documentation

---

## 👤 Author

Adam Wiszniewski (Saris/Sartis)

Aspiring DevOps Engineer | Python | Docker | Cloud
