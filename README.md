# Elementary (local minimal)

This repo includes a minimal frontend (React + Vite) and backend (FastAPI).

## Prerequisites

- Python 3.10+ (with pip and venv)
- Node.js 16+ and npm
- MySQL 5.7+
- Git

## Setup Instructions

### Ubuntu/Linux

#### Backend Setup

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend Setup

```bash
cd frontend
npm install  # Installs dependencies including Vite and React plugin
npm run dev  # Starts dev server on http://localhost:3000
```

### Windows PowerShell

#### Backend Setup

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend Setup

```powershell
cd frontend
npm install  # Installs dependencies including Vite and React plugin
npm run dev  # Starts dev server on http://localhost:3000
```

## Running the Application

- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- API Health Check: http://localhost:8000/api/health

## Development Workflow

1. Start the backend server in one terminal
2. Start the frontend dev server in another terminal
3. Both servers support hot-reload for development
