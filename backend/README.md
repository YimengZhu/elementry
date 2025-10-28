# Elementary Backend

FastAPI backend for gas chromatography analysis with ML capabilities.

## Prerequisites

- Python 3.10 or higher
- MySQL 5.7 or higher
- Redis (optional, for background tasks)

## Quick Start

### 1. Setup MySQL Database

Create a MySQL database:

```sql
CREATE DATABASE Elementary_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2. Setup Virtual Environment

**Ubuntu/Linux:**
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

**Windows PowerShell:**
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configure Environment

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` and update with your MySQL credentials:

```env
DATABASE_URL=mysql+pymysql://your_user:your_password@localhost:3306/Elementary_db
SECRET_KEY=your-strong-secret-key-here
```

### 4. Run the Application

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Access

- API Root: http://localhost:8000/
- Health Check: http://localhost:8000/health
- API Documentation (Swagger): http://localhost:8000/api/v1/docs
- API Documentation (ReDoc): http://localhost:8000/api/v1/redoc

## Project Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI application
│   ├── core/
│   │   └── config.py        # Configuration settings
│   ├── db/
│   │   └── database.py      # Database connection
│   ├── models/              # SQLAlchemy ORM models
│   ├── schemas/             # Pydantic schemas
│   ├── crud/                # Database operations
│   ├── api/
│   │   ├── deps.py          # Dependencies
│   │   └── v1/              # API v1 endpoints
│   ├── services/            # Business logic (TO BE IMPLEMENTED)
│   └── utils/               # Utilities
├── requirements.txt         # Python dependencies
└── .env.example             # Example environment file
```

## API Endpoints

### Datasets
- `POST /api/v1/datasets/upload` - Upload dataset
- `GET /api/v1/datasets` - List datasets
- `GET /api/v1/datasets/{id}` - Get dataset details
- `GET /api/v1/datasets/{id}/data` - Get dataset rows
- `PUT /api/v1/datasets/{id}` - Update dataset
- `DELETE /api/v1/datasets/{id}` - Delete dataset

### ML Models
- `POST /api/v1/ml-models/train` - Start training
- `GET /api/v1/ml-models` - List models
- `GET /api/v1/ml-models/{id}` - Get model details
- `POST /api/v1/ml-models/{id}/predict` - Make predictions

### Analysis
- `POST /api/v1/analysis/model-analysis` - Run model analysis
- `POST /api/v1/analysis/brightgeo` - Run Brightgeo analysis
- `POST /api/v1/analysis/carbon-number` - Run carbon analysis

### PubChem
- `POST /api/v1/pubchem/inchikey-to-smiles` - Batch InChiKey conversion
- `POST /api/v1/pubchem/boiling-point` - Get boiling point
- `POST /api/v1/pubchem/draw-molecules` - Draw molecular structures

## Development Status

✅ **Complete**: Database models, schemas, CRUD operations, API endpoint structure
⏳ **To Implement**: Service layer logic (parsing, ML training, analysis algorithms)

Currently, all endpoints return `501 Not Implemented` until services are implemented.

## Troubleshooting

### MySQL Connection Error
1. Verify MySQL is running: `systemctl status mysql`
2. Check credentials in `.env`
3. Ensure database exists: `SHOW DATABASES;`

### Port Already in Use
```bash
# Find and kill process on port 8000
lsof -i :8000
kill -9 <PID>
```

## Testing

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=app tests/
```
