# FastAPI Playground

This project is structured using a professional, domain-driven (feature-based) modular architecture.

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
