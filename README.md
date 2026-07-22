# FastAPI Playground

This project is structured using a professional, domain-driven modular architecture designed for scalability, maintainability, and clean separation of concerns.

## 🏗 Project Architecture

```
fastapi-playground/
├── app/
│   ├── api/                  # API Routers & Endpoints
│   │   └── v1/               # Version 1 API routes (auth, users, etc.)
│   ├── core/                 # Core settings & application logger
│   ├── database/             # Database connection, session & engine management
│   ├── dependencies/         # FastAPI Dependency Injection (Auth context, etc.)
│   ├── exceptions/           # Custom exception classes & global exception handlers
│   ├── middleware/           # Custom HTTP middlewares (logging, CORS, headers)
│   ├── models/               # SQLAlchemy ORM Models (Database schema)
│   ├── schemas/              # Pydantic Schemas / DTOs (Payload validation & serialization)
│   ├── security/             # Hashing (Bcrypt) & JWT token utilities
│   ├── services/             # Business Logic Layer (Decoupled service routines)
│   └── main.py               # FastAPI application entrypoint & app factory
├── migration/                # Alembic database migrations & revision history
├── .env.example              # Sample environment configuration file
├── alembic.ini               # Alembic migration configuration
├── requirements.txt          # Python project dependencies
└── README.md                 # Project documentation
```

### Architectural Layering & Principles

The application adheres to **Clean Architecture** principles:

- **Presentation Layer (`app/api/`)**: Handles HTTP requests/responses and route definitions. Routes stay lean by delegating work to services.
- **Business Logic Layer (`app/services/`)**: Encapsulates core business rules and operations, ensuring code reusability and isolated unit testing.
- **Data Access Layer (`app/models/` & `app/database/`)**: Defines database entities with SQLAlchemy ORM and manages connection pooling and sessions.
- **Validation & Serialization Layer (`app/schemas/`)**: Utilizes Pydantic to strictly validate request bodies and serialize output JSON structures.
- **Cross-Cutting Concerns**: 
  - `app/core/`: Application configurations via Pydantic `BaseSettings` and structured logging.
  - `app/security/`: Password hashing (PassLib/Bcrypt) and JWT token generation/decoding.
  - `app/exceptions/`: Centralized custom exception definitions and global handling.
  - `app/middleware/`: Global HTTP request/response logging and middleware setup.

### 🔄 Request Lifecycle & Data Flow

```mermaid
sequenceDiagram
    autonumber
    actor Client
    participant MW as Middleware Layer
    participant Router as API Router (v1)
    participant Dep as Dependencies (Auth/DB)
    participant Service as Service Layer
    participant Model as ORM / Database
    participant Schema as Pydantic Schema

    Client->>MW: HTTP Request
    MW->>Router: Forward Request
    Router->>Dep: Resolve Dependencies (DB Session, Auth)
    Dep-->>Router: Inject DB Session & Current User
    Router->>Service: Invoke Business Logic
    Service->>Model: Execute DB Operations (CRUD)
    Model-->>Service: Return ORM Model Instance
    Service-->>Router: Return Domain Object / Result
    Router->>Schema: Serialize to Response DTO
    Schema-->>MW: Formatted JSON Payload
    MW-->>Client: HTTP Response (200 OK)
```

## Getting Started

### 1. Prerequisites
Ensure you have **Python 3.10+** installed on your system.

### 2. Environment Configuration
Copy the sample environment variables file:
```bash
cp .env.example .env
```

### 3. Create a Virtual Environment & Install Dependencies
Run the following commands in your terminal:
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On Windows (CMD):
.\venv\Scripts\activate.bat
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 4. Run the Application
Start the development server using `uvicorn`:
```bash
uvicorn app.main:app --reload
```

Your API documentation (Swagger UI) will be available at [http://localhost:8000/docs](http://localhost:8000/docs).
health check is available at [http://localhost:8000/health](http://localhost:8000/health).
