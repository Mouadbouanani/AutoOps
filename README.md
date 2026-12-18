# AutoOps - IT Infrastructure Automation & Monitoring Platform

AutoOps is an infrastructure automation platform designed to simplify server management, application deployment, and infrastructure monitoring.

The project combines **Python, FastAPI, PostgreSQL, Ansible, and Docker** to provide a foundation for automating IT operations through a REST API.

## Project Objectives

- Manage server inventory through a REST API.
- Store infrastructure information in PostgreSQL.
- Automate application deployment using Ansible.
- Execute infrastructure automation tasks from a centralized backend.
- Build a foundation for infrastructure monitoring and CI/CD.

## Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Database | PostgreSQL, SQLAlchemy |
| Automation | Ansible |
| Containers | Docker, Docker Compose |
| API Documentation | Swagger / OpenAPI |
| Testing | Pytest, HTTPX |
| Environment | Ubuntu on WSL |

## Architecture

```text
              User / Administrator
                       |
                       v
                FastAPI REST API
                       |
            +----------+----------+
            |                     |
            v                     v
      PostgreSQL             Ansible Service
      Server Inventory             |
                                  v
                           Ansible Playbooks
                                  |
                                  v
                         Managed Infrastructure
```

## Implemented Features

### 1. Server Management

REST API endpoints to:
- Register new servers.
- Retrieve all registered servers.
- Retrieve a server by ID.
- Update server information.
- Delete a server.

### 2. Database Integration

- PostgreSQL database.
- SQLAlchemy ORM.
- Server inventory persistence.
- Environment-based database configuration.

### 3. Infrastructure Automation

- Ansible inventory configuration.
- System information gathering.
- Application deployment playbook.
- Reusable Ansible roles.
- Jinja2 templates.
- Deployment verification.

### 4. FastAPI-Ansible Integration

The backend can trigger Ansible playbooks through a REST endpoint and return:
- Deployment status.
- Execution output.
- Return code.
- Error information.

## Project Structure

```text
AutoOps/
├── ansible/
│   ├── inventory/
│   │   └── hosts.ini
│   ├── playbooks/
│   │   ├── system_info.yml
│   │   └── deploy_app.yml
│   ├── roles/
│   │   ├── system_info/
│   │   └── app_deploy/
│   ├── templates/
│   │   └── index.html.j2
│   └── ansible.cfg
│
├── backend/
│   └── app/
│       ├── api/
│       │   └── routes/
│       ├── models/
│       ├── schemas/
│       ├── services/
│       ├── db/
│       └── main.py
│
├── compose.yaml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.12+
- Docker Desktop with WSL integration
- Ubuntu on WSL
- Ansible
- Git

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AutoOps.git
cd AutoOps
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://autoops_user:YOUR_PASSWORD@localhost:5432/autoops
```

Use your own local database credentials. Never commit `.env` to GitHub.

### 5. Start PostgreSQL

```bash
docker compose up -d
```

### 6. Run the API

```bash
uvicorn backend.app.main:app --reload
```

The API will be available at:

- API: http://localhost:8000
- Swagger documentation: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/api/servers/` | Register a server |
| GET | `/api/servers/` | List all servers |
| GET | `/api/servers/{id}` | Get server details |
| PUT | `/api/servers/{id}` | Update a server |
| DELETE | `/api/servers/{id}` | Delete a server |
| POST | `/api/deployments/` | Execute an Ansible deployment |

## Running Tests

Activate the virtual environment, then run:

```bash
python3 -m pytest -v
```

## Ansible Commands

Check the inventory:

```bash
ansible-inventory -i ansible/inventory/hosts.ini --list
```

Run the system information playbook:

```bash
ansible-playbook ansible/playbooks/system_info.yml
```

Run the deployment playbook:

```bash
ansible-playbook ansible/playbooks/deploy_app.yml
```

## Roadmap

The following capabilities are planned for future development:

- [ ] Prometheus metrics collection.
- [ ] Node Exporter integration.
- [ ] Grafana dashboards.
- [ ] Expanded automated testing.
- [ ] Backend containerization.
- [ ] Jenkins CI/CD pipeline.
- [ ] Improved infrastructure deployment workflows.

## Project Status

**In Development**

AutoOps is being developed incrementally, with a focus on practical infrastructure automation, backend development, and DevOps practices.

---

Developed as a hands-on project to explore IT automation and infrastructure management.
