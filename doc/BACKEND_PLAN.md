# Elementary Backend Implementation Plan
## Database-Centric Architecture

---

## 🎯 Architecture Overview

**Core Principle**: All data stored in PostgreSQL database, no file-based storage except temporary uploads and generated images/reports.

**Technology Stack**:
- **Backend**: FastAPI + SQLAlchemy 2.0 + Alembic
- **Database**: PostgreSQL 14+ (JSONB for flexible data, array types)
- **Caching**: Redis (query results, computed features)
- **Tasks**: Celery + Redis (long-running ML tasks)
- **ML**: scikit-learn, RDKit, PubChemPy
- **Storage**: MinIO/S3 (only for generated visualizations)

---

## 📊 Database Schema Design

### 1. Core Tables

#### `users` (for future multi-user support)
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    username VARCHAR(100) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
```

#### `datasets`
Stores imported GC×GC dataset metadata and data
```sql
CREATE TABLE datasets (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    data_type VARCHAR(50), -- 'gc_gc', 'smiles', 'inchikey', 'custom'
    row_count INTEGER,
    column_count INTEGER,
    columns JSONB, -- Store column names and types: {"rt1": "float", "rt2": "float", "intensity": "float"}
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_datasets_user (user_id),
    INDEX idx_datasets_created (created_at)
);
```

#### `dataset_rows`
Stores actual data rows from datasets
```sql
CREATE TABLE dataset_rows (
    id BIGSERIAL PRIMARY KEY,
    dataset_id UUID REFERENCES datasets(id) ON DELETE CASCADE,
    row_index INTEGER NOT NULL,
    data JSONB NOT NULL, -- Flexible storage: {"rt1": 1.23, "rt2": 4.56, "compound": "benzene", ...}
    created_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_dataset_rows_dataset (dataset_id),
    INDEX idx_dataset_rows_data (data) USING GIN -- Enable fast JSONB queries
);
```

#### `compounds`
Chemical compound information
```sql
CREATE TABLE compounds (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255),
    smiles TEXT UNIQUE NOT NULL,
    inchikey VARCHAR(27) UNIQUE,
    molecular_formula VARCHAR(100),
    molecular_weight FLOAT,
    boiling_point FLOAT,
    boiling_point_source VARCHAR(50), -- 'pubchem', 'predicted', 'manual'
    pubchem_cid INTEGER,
    structure_2d_svg TEXT, -- Store SVG directly
    structure_2d_png BYTEA, -- Store PNG binary
    carbon_number INTEGER,
    properties JSONB, -- Additional properties
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_compounds_smiles (smiles),
    INDEX idx_compounds_inchikey (inchikey),
    INDEX idx_compounds_carbon (carbon_number)
);
```

### 2. ML Model Tables

#### `ml_models`
Store trained ML models metadata
```sql
CREATE TABLE ml_models (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    name VARCHAR(255) NOT NULL,
    model_type VARCHAR(50) NOT NULL, -- 'knn', 'random_forest', 'svm', 'neural_network'
    hyperparameters JSONB NOT NULL, -- {"n_neighbors": 5, "weights": "uniform"}
    training_dataset_id UUID REFERENCES datasets(id),
    model_binary BYTEA NOT NULL, -- Store pickled model directly in DB
    model_size_bytes INTEGER,
    metrics JSONB, -- {"accuracy": 0.95, "precision": 0.93, "recall": 0.94, "f1": 0.935}
    confusion_matrix JSONB, -- Store as 2D array
    feature_importance JSONB,
    training_config JSONB, -- Full training configuration
    status VARCHAR(50) DEFAULT 'training', -- 'training', 'completed', 'failed'
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_ml_models_user (user_id),
    INDEX idx_ml_models_type (model_type),
    INDEX idx_ml_models_status (status)
);
```

#### `training_jobs`
Track model training progress
```sql
CREATE TABLE training_jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    model_id UUID REFERENCES ml_models(id),
    dataset_id UUID REFERENCES datasets(id) ON DELETE CASCADE,
    status VARCHAR(50) DEFAULT 'queued', -- 'queued', 'running', 'completed', 'failed', 'cancelled'
    progress INTEGER DEFAULT 0, -- 0-100
    current_step VARCHAR(255), -- 'preprocessing', 'training', 'evaluating'
    hyperparameter_config JSONB,
    train_test_split FLOAT,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    error_message TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_training_jobs_user (user_id),
    INDEX idx_training_jobs_status (status)
);
```

#### `training_history`
Store training metrics over iterations
```sql
CREATE TABLE training_history (
    id BIGSERIAL PRIMARY KEY,
    training_job_id UUID REFERENCES training_jobs(id) ON DELETE CASCADE,
    iteration INTEGER,
    hyperparameters JSONB, -- Current hyperparameters being tested
    metrics JSONB, -- Results for this iteration
    created_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_training_history_job (training_job_id)
);
```

### 3. Analysis Tables

#### `analysis_jobs`
Track all analysis jobs
```sql
CREATE TABLE analysis_jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    job_type VARCHAR(50) NOT NULL, -- 'model_analysis', 'brightgeo', 'carbon_analysis', 'smiles_search'
    dataset_id UUID REFERENCES datasets(id),
    model_id UUID REFERENCES ml_models(id), -- If model analysis
    config JSONB, -- Analysis-specific configuration
    status VARCHAR(50) DEFAULT 'queued',
    progress INTEGER DEFAULT 0,
    result_summary JSONB, -- High-level results
    error_message TEXT,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_analysis_jobs_user (user_id),
    INDEX idx_analysis_jobs_type (job_type),
    INDEX idx_analysis_jobs_status (status)
);
```

#### `analysis_results`
Store detailed analysis results
```sql
CREATE TABLE analysis_results (
    id BIGSERIAL PRIMARY KEY,
    analysis_job_id UUID REFERENCES analysis_jobs(id) ON DELETE CASCADE,
    row_index INTEGER,
    input_data JSONB, -- Original input row
    predictions JSONB, -- Model predictions or analysis output
    confidence_scores JSONB,
    features JSONB, -- Extracted features
    created_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_analysis_results_job (analysis_job_id),
    INDEX idx_analysis_results_predictions (predictions) USING GIN
);
```

#### `brightgeo_analysis`
Store Brightgeo-specific analysis results
```sql
CREATE TABLE brightgeo_analysis (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    analysis_job_id UUID REFERENCES analysis_jobs(id) ON DELETE CASCADE,
    dataset_id UUID REFERENCES datasets(id),
    compound_id UUID REFERENCES compounds(id),
    retention_time_1 FLOAT,
    retention_time_2 FLOAT,
    intensity FLOAT,
    identified_compound VARCHAR(255),
    similarity_score FLOAT,
    match_quality VARCHAR(50),
    created_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_brightgeo_job (analysis_job_id),
    INDEX idx_brightgeo_compound (compound_id)
);
```

#### `carbon_number_analysis`
Store carbon number distribution analysis
```sql
CREATE TABLE carbon_number_analysis (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    analysis_job_id UUID REFERENCES analysis_jobs(id) ON DELETE CASCADE,
    carbon_number INTEGER NOT NULL,
    compound_count INTEGER,
    percentage FLOAT,
    avg_intensity FLOAT,
    statistics JSONB, -- {"mean": x, "std": y, "min": z, "max": w}
    created_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_carbon_analysis_job (analysis_job_id),
    INDEX idx_carbon_analysis_number (carbon_number)
);
```

### 4. PubChem Integration Tables

#### `pubchem_queries`
Cache PubChem API queries
```sql
CREATE TABLE pubchem_queries (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    query_type VARCHAR(50) NOT NULL, -- 'inchikey_to_smiles', 'boiling_point', 'properties'
    query_input TEXT NOT NULL, -- InChiKey, CID, SMILES
    response_data JSONB, -- Cached response
    pubchem_cid INTEGER,
    success BOOLEAN DEFAULT TRUE,
    error_message TEXT,
    cached_at TIMESTAMP DEFAULT NOW(),
    expires_at TIMESTAMP, -- Cache expiration
    INDEX idx_pubchem_type_input (query_type, query_input),
    INDEX idx_pubchem_expires (expires_at)
);
```

#### `batch_conversion_jobs`
Track batch InChiKey to SMILES conversions
```sql
CREATE TABLE batch_conversion_jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    dataset_id UUID REFERENCES datasets(id),
    inchikey_column VARCHAR(255),
    status VARCHAR(50) DEFAULT 'queued',
    progress INTEGER DEFAULT 0,
    total_count INTEGER,
    success_count INTEGER DEFAULT 0,
    failed_count INTEGER DEFAULT 0,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_batch_conversion_user (user_id),
    INDEX idx_batch_conversion_status (status)
);
```

#### `conversion_results`
Store individual conversion results
```sql
CREATE TABLE conversion_results (
    id BIGSERIAL PRIMARY KEY,
    batch_job_id UUID REFERENCES batch_conversion_jobs(id) ON DELETE CASCADE,
    inchikey VARCHAR(27) NOT NULL,
    smiles TEXT,
    compound_id UUID REFERENCES compounds(id),
    success BOOLEAN,
    error_message TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_conversion_batch (batch_job_id),
    INDEX idx_conversion_inchikey (inchikey)
);
```

### 5. Visualization & Reports Tables

#### `visualizations`
Store generated charts and images
```sql
CREATE TABLE visualizations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    related_job_id UUID, -- analysis_job_id or training_job_id
    viz_type VARCHAR(50), -- 'confusion_matrix', '2d_structure', 'carbon_distribution', 'scatter_plot'
    format VARCHAR(10), -- 'png', 'svg', 'pdf'
    image_data BYTEA, -- Store image binary
    image_url TEXT, -- Or S3/MinIO URL
    metadata JSONB, -- Chart parameters, labels, etc.
    created_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_viz_user (user_id),
    INDEX idx_viz_job (related_job_id)
);
```

#### `reports`
Store generated analysis reports
```sql
CREATE TABLE reports (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    report_type VARCHAR(50), -- 'analysis', 'training', 'comparison'
    title VARCHAR(255),
    content JSONB, -- Structured report data
    pdf_data BYTEA, -- Generated PDF
    related_jobs UUID[], -- Array of job IDs
    created_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_reports_user (user_id),
    INDEX idx_reports_type (report_type)
);
```

### 6. System Tables

#### `background_tasks`
Track all async tasks
```sql
CREATE TABLE background_tasks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    task_type VARCHAR(50) NOT NULL,
    task_id VARCHAR(255) UNIQUE, -- Celery task ID
    status VARCHAR(50) DEFAULT 'pending',
    progress INTEGER DEFAULT 0,
    result JSONB,
    error TEXT,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_tasks_type (task_type),
    INDEX idx_tasks_status (status)
);
```

---

## 🔧 Backend Implementation Details

### Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                      # FastAPI app initialization
│   ├── config.py                    # Configuration settings
│   ├── database.py                  # Database connection
│   │
│   ├── models/                      # SQLAlchemy ORM models
│   │   ├── __init__.py
│   │   ├── dataset.py               # Dataset, DatasetRow
│   │   ├── compound.py              # Compound
│   │   ├── ml_model.py              # MLModel, TrainingJob, TrainingHistory
│   │   ├── analysis.py              # AnalysisJob, AnalysisResult, BrightgeoAnalysis, CarbonAnalysis
│   │   ├── pubchem.py               # PubChemQuery, BatchConversionJob, ConversionResult
│   │   ├── visualization.py         # Visualization, Report
│   │   ├── background_task.py       # BackgroundTask
│   │   └── user.py                  # User (future)
│   │
│   ├── schemas/                     # Pydantic schemas for API
│   │   ├── __init__.py
│   │   ├── dataset.py               # DatasetCreate, DatasetResponse, DatasetUpload
│   │   ├── compound.py              # CompoundCreate, CompoundResponse
│   │   ├── ml_model.py              # ModelCreate, ModelResponse, TrainingRequest
│   │   ├── analysis.py              # AnalysisRequest, AnalysisResponse
│   │   ├── pubchem.py               # ConversionRequest, ConversionResponse
│   │   └── common.py                # Common schemas (Pagination, Status, etc.)
│   │
│   ├── api/                         # API routes
│   │   ├── __init__.py
│   │   ├── deps.py                  # Dependencies (DB session, auth)
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── datasets.py          # Dataset CRUD endpoints
│   │       ├── compounds.py         # Compound management
│   │       ├── ml_models.py         # ML model endpoints
│   │       ├── training.py          # Training endpoints
│   │       ├── analysis.py          # Analysis endpoints
│   │       ├── pubchem.py           # PubChem integration
│   │       ├── visualizations.py    # Visualization endpoints
│   │       └── tasks.py             # Background task status
│   │
│   ├── crud/                        # Database operations
│   │   ├── __init__.py
│   │   ├── base.py                  # Base CRUD class
│   │   ├── dataset.py               # Dataset operations
│   │   ├── compound.py              # Compound operations
│   │   ├── ml_model.py              # Model operations
│   │   ├── analysis.py              # Analysis operations
│   │   └── pubchem.py               # PubChem cache operations
│   │
│   ├── services/                    # Business logic
│   │   ├── __init__.py
│   │   ├── dataset_service.py       # Parse uploaded files → DB
│   │   ├── ml_service.py            # Model training, inference
│   │   ├── analysis_service.py      # Analysis algorithms
│   │   ├── brightgeo_service.py     # Brightgeo analysis
│   │   ├── carbon_analysis_service.py
│   │   ├── pubchem_service.py       # PubChem API client
│   │   ├── visualization_service.py # Chart generation
│   │   └── report_service.py        # Report generation
│   │
│   ├── tasks/                       # Celery tasks
│   │   ├── __init__.py
│   │   ├── celery_app.py            # Celery configuration
│   │   ├── training_tasks.py        # Async training
│   │   ├── analysis_tasks.py        # Async analysis
│   │   └── pubchem_tasks.py         # Batch conversions
│   │
│   └── utils/                       # Utilities
│       ├── __init__.py
│       ├── validators.py            # Input validation
│       ├── parsers.py               # CSV/Excel parsers
│       ├── chemistry.py             # RDKit utilities
│       └── pagination.py            # Pagination helpers
│
├── alembic/                         # Database migrations
│   ├── versions/
│   └── env.py
├── tests/                           # Tests
├── requirements.txt
├── .env
└── README.md
```

---

## 🚀 API Endpoints Specification

### Base URL: `/api/v1`

---

## 1. Dataset Management APIs

### `POST /datasets/upload`
Upload and parse CSV/Excel file, store data in database

**Request**:
```json
{
  "name": "GC×GC Analysis Data",
  "description": "Sample data from experiment #123",
  "file": "multipart/form-data"
}
```

**Process**:
1. Receive file upload
2. Parse CSV/Excel
3. Detect column types automatically
4. Create `datasets` record
5. Insert rows into `dataset_rows` in batch
6. Return dataset ID

**Response**:
```json
{
  "id": "uuid",
  "name": "GC×GC Analysis Data",
  "data_type": "gc_gc",
  "row_count": 5000,
  "column_count": 15,
  "columns": {
    "rt1": "float",
    "rt2": "float",
    "intensity": "float",
    "compound_name": "string"
  },
  "created_at": "2024-01-15T10:30:00Z"
}
```

---

### `GET /datasets`
List all datasets with pagination

**Query Parameters**:
- `page`: integer (default: 1)
- `page_size`: integer (default: 20, max: 100)
- `data_type`: string (filter by type)
- `sort_by`: string (default: created_at)
- `order`: string (asc/desc, default: desc)

**Response**:
```json
{
  "total": 45,
  "page": 1,
  "page_size": 20,
  "data": [
    {
      "id": "uuid",
      "name": "Dataset 1",
      "row_count": 5000,
      "column_count": 15,
      "created_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

---

### `GET /datasets/{dataset_id}`
Get dataset metadata

**Response**:
```json
{
  "id": "uuid",
  "name": "GC×GC Analysis Data",
  "description": "Sample data",
  "data_type": "gc_gc",
  "row_count": 5000,
  "column_count": 15,
  "columns": {...},
  "created_at": "2024-01-15T10:30:00Z"
}
```

---

### `GET /datasets/{dataset_id}/data`
Get dataset rows with pagination and filtering

**Query Parameters**:
- `page`: integer
- `page_size`: integer
- `columns`: string[] (select specific columns)
- `filter`: string (JSONB query filter)
- `sort_by`: string

**Response**:
```json
{
  "total": 5000,
  "page": 1,
  "page_size": 100,
  "data": [
    {
      "row_index": 0,
      "data": {
        "rt1": 1.23,
        "rt2": 4.56,
        "intensity": 12000,
        "compound": "benzene"
      }
    }
  ]
}
```

---

### `PUT /datasets/{dataset_id}`
Update dataset metadata

**Request**:
```json
{
  "name": "Updated name",
  "description": "Updated description"
}
```

---

### `DELETE /datasets/{dataset_id}`
Delete dataset and all associated rows

---

### `POST /datasets/{dataset_id}/rows`
Add rows to existing dataset

**Request**:
```json
{
  "rows": [
    {"rt1": 1.23, "rt2": 4.56, "intensity": 12000},
    {"rt1": 1.45, "rt2": 4.78, "intensity": 15000}
  ]
}
```

---

### `GET /datasets/{dataset_id}/statistics`
Get statistical summary of dataset

**Response**:
```json
{
  "row_count": 5000,
  "column_statistics": {
    "rt1": {
      "min": 0.5,
      "max": 10.2,
      "mean": 5.3,
      "std": 2.1
    },
    "intensity": {
      "min": 100,
      "max": 50000,
      "mean": 12000,
      "std": 8000
    }
  }
}
```

---

## 2. Compound Management APIs

### `POST /compounds`
Create or update compound entry

**Request**:
```json
{
  "smiles": "C1=CC=CC=C1",
  "name": "Benzene",
  "inchikey": "UHOVQNZJYSORNB-UHFFFAOYSA-N",
  "molecular_formula": "C6H6",
  "boiling_point": 80.1,
  "properties": {
    "density": 0.876,
    "melting_point": 5.5
  }
}
```

**Response**:
```json
{
  "id": "uuid",
  "smiles": "C1=CC=CC=C1",
  "name": "Benzene",
  "inchikey": "UHOVQNZJYSORNB-UHFFFAOYSA-N",
  "molecular_weight": 78.11,
  "carbon_number": 6,
  "structure_2d_svg": "<svg>...</svg>",
  "created_at": "2024-01-15T10:30:00Z"
}
```

---

### `GET /compounds`
List compounds with filtering

**Query Parameters**:
- `page`, `page_size`
- `carbon_number`: integer
- `search`: string (search name, formula)
- `min_boiling_point`, `max_boiling_point`: float

---

### `GET /compounds/{compound_id}`
Get compound details

---

### `GET /compounds/by-smiles/{smiles}`
Get compound by SMILES

---

### `GET /compounds/by-inchikey/{inchikey}`
Get compound by InChiKey

---

### `GET /compounds/{compound_id}/structure`
Get 2D molecular structure image

**Query Parameters**:
- `format`: png|svg (default: png)
- `size`: integer (default: 300)

**Response**: Image file

---

## 3. ML Model APIs

### `POST /ml-models/train`
Start model training job

**Request**:
```json
{
  "name": "KNN Model v1",
  "model_type": "knn",
  "dataset_id": "uuid",
  "hyperparameters": {
    "n_neighbors_min": 1,
    "n_neighbors_max": 10,
    "weights": "uniform"
  },
  "training_config": {
    "train_test_split": 0.8,
    "cross_validation_folds": 5,
    "evaluation_metrics": ["accuracy", "precision", "recall", "f1"]
  },
  "feature_columns": ["rt1", "rt2", "intensity"],
  "target_column": "compound_class"
}
```

**Response**:
```json
{
  "training_job_id": "uuid",
  "model_id": "uuid",
  "status": "queued",
  "created_at": "2024-01-15T10:30:00Z"
}
```

---

### `GET /ml-models/training/{job_id}/status`
Get training job status

**Response**:
```json
{
  "id": "uuid",
  "status": "running",
  "progress": 45,
  "current_step": "Grid search k=5",
  "started_at": "2024-01-15T10:30:00Z",
  "estimated_completion": "2024-01-15T10:45:00Z"
}
```

---

### `GET /ml-models/training/{job_id}/history`
Get training metrics history

**Response**:
```json
{
  "job_id": "uuid",
  "iterations": [
    {
      "iteration": 1,
      "hyperparameters": {"n_neighbors": 1, "weights": "uniform"},
      "metrics": {"accuracy": 0.85, "f1": 0.82}
    },
    {
      "iteration": 2,
      "hyperparameters": {"n_neighbors": 2, "weights": "uniform"},
      "metrics": {"accuracy": 0.88, "f1": 0.86}
    }
  ],
  "best_iteration": 5,
  "best_metrics": {"accuracy": 0.95, "f1": 0.93}
}
```

---

### `GET /ml-models`
List trained models

**Query Parameters**:
- `page`, `page_size`
- `model_type`: string
- `min_accuracy`: float

**Response**:
```json
{
  "total": 12,
  "data": [
    {
      "id": "uuid",
      "name": "KNN Model v1",
      "model_type": "knn",
      "hyperparameters": {"n_neighbors": 5},
      "metrics": {"accuracy": 0.95},
      "created_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

---

### `GET /ml-models/{model_id}`
Get model details

**Response**:
```json
{
  "id": "uuid",
  "name": "KNN Model v1",
  "model_type": "knn",
  "hyperparameters": {"n_neighbors": 5, "weights": "uniform"},
  "metrics": {
    "accuracy": 0.95,
    "precision": 0.93,
    "recall": 0.94,
    "f1": 0.935,
    "roc_auc": 0.96
  },
  "confusion_matrix": [[850, 50], [30, 870]],
  "feature_importance": {"rt1": 0.45, "rt2": 0.35, "intensity": 0.20},
  "training_dataset_id": "uuid",
  "model_size_bytes": 1048576,
  "created_at": "2024-01-15T10:30:00Z"
}
```

---

### `DELETE /ml-models/{model_id}`
Delete model

---

### `POST /ml-models/{model_id}/predict`
Make predictions using trained model

**Request**:
```json
{
  "dataset_id": "uuid"
}
```

**Response**:
```json
{
  "analysis_job_id": "uuid",
  "status": "queued"
}
```

---

## 4. Analysis APIs

### `POST /analysis/model-analysis`
Run model-based analysis

**Request**:
```json
{
  "dataset_id": "uuid",
  "model_id": "uuid",
  "config": {
    "save_predictions": true,
    "confidence_threshold": 0.8
  }
}
```

**Response**:
```json
{
  "analysis_job_id": "uuid",
  "status": "queued",
  "created_at": "2024-01-15T10:30:00Z"
}
```

---

### `POST /analysis/brightgeo`
Run Brightgeo analysis

**Request**:
```json
{
  "dataset_id": "uuid",
  "config": {
    "smiles_search": true,
    "generate_visualization": true,
    "output_format": ["csv", "json"]
  }
}
```

---

### `POST /analysis/carbon-number`
Analyze carbon number distribution

**Request**:
```json
{
  "dataset_id": "uuid",
  "config": {
    "generate_histogram": true,
    "generate_statistics": true
  }
}
```

**Response**:
```json
{
  "analysis_job_id": "uuid",
  "status": "queued"
}
```

---

### `GET /analysis/{job_id}/status`
Get analysis job status

**Response**:
```json
{
  "id": "uuid",
  "job_type": "brightgeo",
  "status": "running",
  "progress": 65,
  "started_at": "2024-01-15T10:30:00Z"
}
```

---

### `GET /analysis/{job_id}/results`
Get analysis results

**Query Parameters**:
- `page`, `page_size`
- `format`: json|csv (default: json)

**Response**:
```json
{
  "job_id": "uuid",
  "job_type": "brightgeo",
  "status": "completed",
  "result_summary": {
    "total_rows_analyzed": 5000,
    "identified_compounds": 3500,
    "average_confidence": 0.87
  },
  "results": [
    {
      "row_index": 0,
      "input_data": {"rt1": 1.23, "rt2": 4.56},
      "predictions": {
        "compound": "benzene",
        "confidence": 0.95,
        "smiles": "C1=CC=CC=C1"
      }
    }
  ],
  "visualizations": [
    {
      "id": "uuid",
      "viz_type": "scatter_plot",
      "url": "/api/v1/visualizations/uuid"
    }
  ]
}
```

---

### `GET /analysis/{job_id}/results/export`
Export results in various formats

**Query Parameters**:
- `format`: csv|excel|json|pdf

**Response**: File download

---

## 5. PubChem Integration APIs

### `POST /pubchem/inchikey-to-smiles`
Convert InChiKeys to SMILES (batch)

**Request**:
```json
{
  "dataset_id": "uuid",
  "inchikey_column": "inchikey",
  "create_compounds": true
}
```

**Response**:
```json
{
  "batch_job_id": "uuid",
  "status": "queued",
  "total_count": 1000
}
```

---

### `GET /pubchem/batch/{job_id}/status`
Get batch conversion status

**Response**:
```json
{
  "id": "uuid",
  "status": "running",
  "progress": 75,
  "total_count": 1000,
  "success_count": 750,
  "failed_count": 0,
  "estimated_completion": "2024-01-15T10:45:00Z"
}
```

---

### `GET /pubchem/batch/{job_id}/results`
Get conversion results

**Response**:
```json
{
  "batch_job_id": "uuid",
  "status": "completed",
  "total_count": 1000,
  "success_count": 985,
  "failed_count": 15,
  "results": [
    {
      "inchikey": "UHOVQNZJYSORNB-UHFFFAOYSA-N",
      "smiles": "C1=CC=CC=C1",
      "compound_id": "uuid",
      "success": true
    }
  ],
  "failed_entries": [
    {
      "inchikey": "INVALID-KEY",
      "error_message": "Not found in PubChem"
    }
  ]
}
```

---

### `POST /pubchem/boiling-point`
Get or predict boiling point

**Request**:
```json
{
  "smiles": "C1=CC=CC=C1"
}
```

**Response**:
```json
{
  "smiles": "C1=CC=CC=C1",
  "boiling_point": 80.1,
  "source": "pubchem",
  "confidence": 1.0,
  "pubchem_cid": 241
}
```

---

### `POST /pubchem/draw-molecules`
Generate 2D structures (batch)

**Request**:
```json
{
  "dataset_id": "uuid",
  "smiles_column": "smiles",
  "format": "png",
  "size": 300
}
```

**Response**:
```json
{
  "batch_job_id": "uuid",
  "status": "queued",
  "total_count": 500
}
```

---

## 6. Visualization APIs

### `GET /visualizations`
List generated visualizations

**Query Parameters**:
- `page`, `page_size`
- `viz_type`: string
- `related_job_id`: uuid

---

### `GET /visualizations/{viz_id}`
Get visualization

**Response**: Image file (PNG/SVG)

---

### `POST /visualizations/generate`
Generate custom visualization

**Request**:
```json
{
  "viz_type": "scatter_plot",
  "dataset_id": "uuid",
  "config": {
    "x_column": "rt1",
    "y_column": "rt2",
    "color_by": "compound_class",
    "size": [800, 600],
    "title": "GC×GC Retention Times"
  }
}
```

---

## 7. Report APIs

### `POST /reports/generate`
Generate analysis report

**Request**:
```json
{
  "report_type": "analysis",
  "title": "GC×GC Analysis Report",
  "analysis_job_ids": ["uuid1", "uuid2"],
  "include_visualizations": true,
  "format": "pdf"
}
```

**Response**:
```json
{
  "report_id": "uuid",
  "status": "generating"
}
```

---

### `GET /reports/{report_id}`
Get report

**Response**: PDF file or JSON data

---

## 8. Background Task APIs

### `GET /tasks/{task_id}/status`
Get task status (generic endpoint for all background tasks)

**Response**:
```json
{
  "id": "uuid",
  "task_type": "model_training",
  "status": "running",
  "progress": 50,
  "result": null,
  "error": null,
  "started_at": "2024-01-15T10:30:00Z"
}
```

---

### `POST /tasks/{task_id}/cancel`
Cancel running task

---

## 🔄 Data Flow Examples

### Example 1: Upload Dataset and Run Analysis

1. **Upload CSV file**
   ```
   POST /api/v1/datasets/upload
   → Creates dataset_id, parses and stores 5000 rows
   ```

2. **View dataset**
   ```
   GET /api/v1/datasets/{dataset_id}/data?page=1&page_size=100
   → Returns first 100 rows from database
   ```

3. **Train model**
   ```
   POST /api/v1/ml-models/train
   {
     "dataset_id": "...",
     "model_type": "knn",
     "hyperparameters": {...}
   }
   → Creates training_job, runs async
   ```

4. **Check training status**
   ```
   GET /api/v1/ml-models/training/{job_id}/status
   → Returns progress: 45%
   ```

5. **Run analysis with trained model**
   ```
   POST /api/v1/analysis/model-analysis
   {
     "dataset_id": "...",
     "model_id": "..."
   }
   → Creates analysis_job, runs predictions
   ```

6. **Get results**
   ```
   GET /api/v1/analysis/{job_id}/results?page=1
   → Returns predictions stored in analysis_results table
   ```

7. **Export results**
   ```
   GET /api/v1/analysis/{job_id}/results/export?format=csv
   → Generates CSV from database and returns file
   ```

---

## 💾 Implementation Checklist

### Phase 1: Database Setup (Week 1)
- [ ] Setup PostgreSQL database
- [ ] Create Alembic migration scripts
- [ ] Define all SQLAlchemy models
- [ ] Create database initialization script
- [ ] Setup database indexes for performance

### Phase 2: Core APIs (Week 2-3)
- [ ] Implement dataset upload and parsing service
- [ ] Create dataset CRUD operations
- [ ] Implement pagination and filtering
- [ ] Create compound management APIs
- [ ] Setup file upload handling (temp storage)

### Phase 3: ML Integration (Week 4-5)
- [ ] Implement ML model training service
- [ ] Create model serialization/deserialization
- [ ] Build hyperparameter tuning with grid search
- [ ] Store model binaries in database
- [ ] Create prediction service

### Phase 4: Analysis Services (Week 6-7)
- [ ] Implement Brightgeo analysis algorithm
- [ ] Create SMILES search functionality
- [ ] Build carbon number analysis
- [ ] Store analysis results in database
- [ ] Create result retrieval APIs

### Phase 5: PubChem Integration (Week 8)
- [ ] Setup PubChem API client
- [ ] Implement batch conversion service
- [ ] Create caching mechanism
- [ ] Build RDKit structure drawing
- [ ] Store compound data

### Phase 6: Background Tasks (Week 9)
- [ ] Setup Celery and Redis
- [ ] Create async training tasks
- [ ] Create async analysis tasks
- [ ] Implement progress tracking
- [ ] Add task cancellation

### Phase 7: Visualization & Reports (Week 10)
- [ ] Build visualization generation service
- [ ] Store images in database or S3
- [ ] Create report generation service
- [ ] Implement export functionality

### Phase 8: Testing & Optimization (Week 11-12)
- [ ] Write unit tests for all services
- [ ] Create integration tests
- [ ] Optimize database queries
- [ ] Add database connection pooling
- [ ] Implement caching layer
- [ ] Performance testing

---

## 📈 Performance Considerations

### Database Optimization
- **Use JSONB indexes** for fast queries on flexible data
- **Batch inserts** for dataset rows (use `executemany()`)
- **Connection pooling** (SQLAlchemy pool_size=20, max_overflow=40)
- **Query optimization** with `select_related` and `joinedload`
- **Partitioning** for large tables (dataset_rows, analysis_results)

### Caching Strategy
- **Redis cache** for:
  - PubChem API responses (TTL: 30 days)
  - Dataset statistics (TTL: 1 hour)
  - Frequently accessed models (TTL: 12 hours)
- **Database query cache** for expensive aggregations

### Async Processing
- All long-running tasks (>5 seconds) must be async
- Use Celery for:
  - Model training
  - Batch analysis
  - PubChem batch conversions
  - Report generation

### Storage Estimates
- **Dataset row**: ~500 bytes average (JSONB compressed)
- **5000 rows dataset**: ~2.5 MB
- **Model binary**: 1-10 MB (pickled scikit-learn)
- **Image**: 50-500 KB (PNG/SVG)

---

## 🔐 Security Considerations

1. **Input Validation**
   - Validate all SMILES strings
   - Sanitize file uploads
   - Limit dataset size (max 1M rows per upload)

2. **SQL Injection Prevention**
   - Use SQLAlchemy ORM (parameterized queries)
   - Never use raw SQL with user input

3. **Resource Limits**
   - Max file upload: 100 MB
   - Max concurrent training jobs: 5 per user
   - API rate limiting: 1000 req/hour per IP

4. **Authentication** (Future)
   - JWT tokens
   - Role-based access control
   - User owns datasets/models

---

## 📦 Dependencies

```txt
# Core
fastapi==0.109.0
uvicorn[standard]==0.27.0
pydantic==2.5.3
pydantic-settings==2.1.0

# Database
sqlalchemy==2.0.25
alembic==1.13.1
psycopg2-binary==2.9.9

# Async & Tasks
celery==5.3.6
redis==5.0.1
flower==2.0.1  # Celery monitoring

# ML & Data Science
scikit-learn==1.4.0
pandas==2.2.0
numpy==1.26.3
joblib==1.3.2

# Chemistry
rdkit==2023.9.4
pubchempy==1.0.4

# Visualization
matplotlib==3.8.2
seaborn==0.13.1
pillow==10.2.0

# File Handling
openpyxl==3.1.2
python-multipart==0.0.6
aiofiles==23.2.1

# Utilities
python-slugify==8.0.2
python-dotenv==1.0.1

# Testing
pytest==7.4.4
pytest-asyncio==0.23.3
httpx==0.26.0
