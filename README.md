# HR Onboarding Agent

Automated HR onboarding system powered by **LangGraph**, **FastAPI**, and **PostgreSQL**.

## Architecture

```
app/
├── main.py              # FastAPI entry point
├── config.py            # Pydantic settings (.env)
├── database.py          # SQLAlchemy engine + session
├── models/              # ORM models (Employee, Onboarding, Tasks)
├── schemas/             # Pydantic request/response schemas
├── services/            # Business logic (employee CRUD, onboarding workflow)
├── tools/               # LangGraph tools (email, IT, docs, compliance, training, payroll)
├── agent/               # LangGraph agent (state, nodes, graph)
└── api/routes/          # FastAPI route handlers
```

## Quick Start

### 1. Start PostgreSQL (Docker)

```bash
docker compose up -d
```

### 2. Create `.env`

```bash
cp .env.example .env
# Edit .env with your OpenAI API key
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Seed Sample Data

```bash
python scripts/seed.py
```

### 5. Run the Server

```bash
uvicorn app.main:app --reload --port 8000
```

## API Endpoints

### Employees
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/employees/` | List all employees |
| GET | `/api/v1/employees/pending` | List employees needing onboarding |
| GET | `/api/v1/employees/{id}` | Get employee details |
| POST | `/api/v1/employees/` | Create new employee |
| PATCH | `/api/v1/employees/{id}` | Update employee |

### Onboarding
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/onboarding/{employee_id}` | Get onboarding status |
| POST | `/api/v1/onboarding/` | Create onboarding record |
| POST | `/api/v1/onboarding/{id}/start` | Start onboarding |

### Agent
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/agent/chat` | Chat with onboarding agent |
| POST | `/api/v1/agent/onboard/{employee_id}` | Auto-onboard one employee |
| POST | `/api/v1/agent/onboard-all` | Auto-onboard all pending employees |

## Onboarding Tasks (Industry Standard)

The agent executes these 12 tasks in order for each new hire:

1. **Data Verification** — validate all required employee fields
2. **Offer Letter** — generate formal offer letter
3. **Compliance Docs** — NDA, I-9, W-4, policy acknowledgements
4. **Corporate Email** — provision company email account
5. **Software Access** — grant Slack, Jira, GitHub, dept-specific tools
6. **Equipment** — order laptop, peripherals, ship/desk setup
7. **Payroll** — add to payroll system
8. **Benefits** — initiate health, dental, vision, 401k enrollment
9. **Training** — enroll in mandatory courses
10. **Orientation** — schedule first-day orientation
11. **Buddy/Mentor** — assign a team mentor for 90 days
12. **Welcome Comms** — send welcome email + notify manager & team
