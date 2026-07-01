# 🚀 Enterprise Data Platform

[![Python 3.12](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111.0-009688.svg?logo=fastapi)](https://fastapi.tiangolo.com)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791.svg?logo=postgresql)](https://www.postgresql.org/)
[![Kafka](https://img.shields.io/badge/Kafka-7.5.0-231F20.svg?logo=apachekafka)](https://kafka.apache.org/)
[![Redis](https://img.shields.io/badge/Redis-7-DC382D.svg?logo=redis)](https://redis.io/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED.svg?logo=docker)](https://www.docker.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 📖 Overview

The **Enterprise Data Platform** is a scalable, robust, and containerized monorepo ecosystem. It provides the foundation for reliable data ingestion, event streaming, data storage, and serving capabilities via a high-performance REST API. 

This platform leverages industry-standard orchestration, streaming, and backend technologies to guarantee data consistency, high availability, and rapid local iteration.

---

## 🏗 Architecture

*(Note: Provide a Mermaid diagram or an embedded image here to describe the specific data flow between services once completely built out.)*

```text
[ Producers / Clients ] 
         │
         ▼
    [ FastAPI ] ───────► [ Redis ] (Caching & Job Broker)
         │
         ├─────────────► [ PostgreSQL ] (Persistent Storage)
         │
         └─────────────► [ Kafka ] (Message Bus) ◄─────► [ Zookeeper ]
```

---

## 💻 Tech Stack

- **Backend / API:** Python 3.12, FastAPI, Uvicorn, SQLAlchemy 2.0, Pydantic, Structlog
- **Storage:** PostgreSQL 16
- **Message Broker & Streaming:** Apache Kafka (Confluent), Zookeeper
- **Cache:** Redis 7 (Alpine)
- **Infrastructure:** Docker, Docker Compose
- **Tooling:** Alembic (Migrations), Pytest, Ruff, Black, Mypy

---

## 📂 Folder Structure

```text
enterprise-data-platform/
├── .github/workflows/      # CI/CD pipelines (GitHub Actions)
├── airflow/                # Data orchestration and DAGs
├── api/                    # FastAPI backend services serving data/metrics
├── dashboards/             # BI / Visualization / Frontend components
├── data/                   # Local sample data (ignored by git)
├── docker/                 # Custom Dockerfiles for platform services
├── docs/                   # Platform documentation and architectural decision records (ADRs)
├── kafka/                  # Streaming infrastructure and producer/consumer configurations
├── monitoring/             # Observability stack (Prometheus, Grafana, etc.)
├── postgres/               # Relational database schemas and initialization scripts
├── scripts/                # Utility scripts for local setup and operations
├── spark/                  # Big data processing jobs
├── terraform/              # Infrastructure as Code for provisioning cloud resources
├── tests/                  # End-to-end integration tests
└── docker-compose.yml      # Base container orchestration
```

---

## 🚀 How to Run

### 1. Prerequisites
- [Docker](https://www.docker.com/products/docker-desktop/) installed and running.
- [Docker Compose](https://docs.docker.com/compose/install/) available.

### 2. Environment Setup
Create a `.env` file for the API service to supply local environment variables:
```bash
cp api/.env.example api/.env
```

### 3. Start the Infrastructure
Spin up the platform (FastAPI, Postgres, Redis, Kafka, and Zookeeper) in detached mode:
```bash
docker-compose up -d
```
*Note: PostgreSQL will automatically initialize with the schemas defined in `postgres/init/init.sql` on the first launch.*

### 4. Verify Services
- **API Health Check**: [http://localhost:8000/api/v1/health](http://localhost:8000/api/v1/health)
- **API Swagger Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **Postgres**: Available on port `5432`
- **Redis**: Available on port `6379`
- **Kafka**: Available on port `9092` (from host) and `29092` (internally)

---

## 🛣 Future Features

- [ ] Implementation of Airflow DAGs for ETL orchestration.
- [ ] PySpark integration for heavy batch processing workloads.
- [ ] Prometheus and Grafana monitoring stacks.
- [ ] Terraform definitions for AWS/GCP cloud deployments.
- [ ] Interactive dashboards and frontend UI implementation.
- [ ] Alembic migration configurations for the API.

---

## 🔌 API

The backend currently exposes standard platform health checks. A full OpenAPI / Swagger documentation portal is automatically generated and accessible when the server is running.

**Endpoints:**
- `GET /api/v1/health` - Check service liveness.
- `GET /api/v1/version` - Retrieve the current API version.
- `GET /docs` - Interactive Swagger UI.

---

## 🤝 Contributing

1. Fork the repository.
2. Create your feature branch (`git checkout -b feature/AmazingFeature`).
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.
6. Right now it will take time to finish as I'm working full time job.

Please make sure to run `ruff`, `black`, and `mypy` on all Python code before committing.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
