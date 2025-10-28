# Elementary System Architecture
## Comprehensive Architecture Plan

---

## 📐 Architecture Overview

### System Type
**Full-Stack Web Application** with ML/AI capabilities for gas chromatography analysis

### Architecture Pattern
**Three-Tier Architecture** with Microservices-inspired backend services
- **Presentation Layer**: React SPA (Single Page Application)
- **Application Layer**: FastAPI REST API + Background Task Workers
- **Data Layer**: PostgreSQL + Redis + Object Storage

### Design Principles
1. **Separation of Concerns**: Clear boundaries between UI, business logic, and data
2. **Stateless API**: RESTful design with JWT authentication
3. **Asynchronous Processing**: Long-running tasks handled by workers
4. **Database-Centric**: Single source of truth in PostgreSQL
5. **Scalability**: Horizontal scaling of API servers and workers
6. **Modularity**: Independent services for ML, analysis, and integration

---

## 🏗️ High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           CLIENT BROWSER                                 │
│                                                                           │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │              React Frontend (Port 3000)                          │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐       │   │
│  │  │   Home   │  │  Model   │  │  Hyper   │  │ Analysis │       │   │
│  │  │  Page    │  │ Analysis │  │Parameter │  │ Methods  │       │   │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘       │   │
│  │                                                                  │   │
│  │  State Management: React Hooks + Context API                    │   │
│  │  HTTP Client: Axios                                             │   │
│  └─────────────────────────────────────────────────────────────────┘   │
└────────────────────────────┬───────────────────────────────────────────┘
                             │ HTTPS/REST API
                             │ JSON payloads
                             ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                         NGINX REVERSE PROXY                              │
│                      (Load Balancer / API Gateway)                       │
│   - SSL/TLS Termination                                                  │
│   - Rate Limiting                                                        │
│   - CORS Headers                                                         │
│   - Static File Serving                                                  │
└────────────────────────────┬───────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                    FASTAPI APPLICATION LAYER                             │
│                          (Port 8000)                                     │
│                                                                           │
│  ┌────────────────────────────────────────────────────────────────┐    │
│  │                    API Gateway / Main App                       │    │
│  │  - Authentication Middleware                                    │    │
│  │  - Request Validation (Pydantic)                               │    │
│  │  - Error Handling                                              │    │
│  │  - OpenAPI Documentation                                       │    │
│  └────────────────────────────────────────────────────────────────┘    │
│                                                                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐                 │
│  │  Dataset API │  │  ML Model    │  │  Analysis    │                 │
│  │  Endpoints   │  │  API         │  │  API         │                 │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘                 │
│         │                  │                  │                          │
│  ┌──────▼──────────────────▼──────────────────▼───────┐                │
│  │              Service Layer                          │                │
│  │  ┌─────────────┐  ┌─────────────┐  ┌────────────┐ │                │
│  │  │  Dataset    │  │  ML         │  │  Analysis  │ │                │
│  │  │  Service    │  │  Service    │  │  Service   │ │                │
│  │  └─────────────┘  └─────────────┘  └────────────┘ │                │
│  │  ┌─────────────┐  ┌─────────────┐  ┌────────────┐ │                │
│  │  │  PubChem    │  │  Visualization│ │  Report   │ │                │
│  │  │  Service    │  │  Service    │  │  Service   │ │                │
│  │  └─────────────┘  └─────────────┘  └────────────┘ │                │
│  └─────────────────────────────────────────────────────┘                │
│                                                                           │
│  ┌──────────────────────────────────────────────────────────────┐      │
│  │              CRUD Layer (Database Operations)                 │      │
│  │  - SQLAlchemy ORM                                             │      │
│  │  - Transaction Management                                     │      │
│  │  - Query Optimization                                         │      │
│  └──────────────────────────────────────────────────────────────┘      │
└────────────────────────┬──────────────────────┬────────────────────────┘
                         │                      │
                         ▼                      ▼
        ┌────────────────────────┐   ┌──────────────────────┐
        │   PostgreSQL Database   │   │   Redis Cache        │
        │      (Port 5432)        │   │   (Port 6379)        │
        │                         │   │                      │
        │  - Primary Data Store   │   │ - Session Cache      │
        │  - JSONB for Flex Data  │   │ - Query Cache        │
        │  - Model Binaries       │   │ - PubChem Cache      │
        │  - Analysis Results     │   │ - Task Queue         │
        └─────────────────────────┘   └──────────────────────┘
                         ▲
                         │
┌────────────────────────┴───────────────────────────────────────────────┐
│                     BACKGROUND TASK WORKERS                             │
│                      (Celery + Redis Queue)                             │
│                                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐                │
│  │  Training    │  │  Analysis    │  │  PubChem     │                │
│  │  Worker      │  │  Worker      │  │  Worker      │                │
│  │              │  │              │  │              │                │
│  │ - Model      │  │ - Brightgeo  │  │ - Batch      │                │
│  │   Training   │  │ - Carbon     │  │   Conversion │                │
│  │ - Grid       │  │   Analysis   │  │ - Structure  │                │
│  │   Search     │  │ - SMILES     │  │   Drawing    │                │
│  └──────────────┘  └──────────────┘  └──────────────┘                │
│                                                                          │
│  ┌──────────────────────────────────────────────────────────┐         │
│  │               Celery Beat (Scheduler)                     │         │
│  │  - Cleanup old data                                       │         │
│  │  - Cache invalidation                                     │         │
│  │  - Health checks                                          │         │
│  └──────────────────────────────────────────────────────────┘         │
└──────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────┐
│                     EXTERNAL INTEGRATIONS                             │
│                                                                        │
│  ┌──────────────────┐          ┌──────────────────┐                 │
│  │  PubChem REST    │          │  Object Storage  │                 │
│  │  API             │          │  (MinIO/S3)      │                 │
│  │                  │          │                  │                 │
│  │ - InChiKey→SMILES│          │ - Generated      │                 │
│  │ - Boiling Points │          │   Images         │                 │
│  │ - Properties     │          │ - PDF Reports    │                 │
│  └──────────────────┘          └──────────────────┘                 │
└──────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────┐
│                       MONITORING & LOGGING                            │
│                                                                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │  Flower      │  │  Prometheus  │  │  Grafana     │              │
│  │  (Celery UI) │  │  (Metrics)   │  │  (Dashboards)│              │
│  └──────────────┘  └──────────────┘  └──────────────┘              │
└──────────────────────────────────────────────────────────────────────┘
```

---

## 🎯 Component Architecture

### 1. Frontend Layer (React + TypeScript)

```
frontend/
├── Presentation Components
│   ├── Home (Landing page)
│   ├── ModelAnalysis (Model analysis UI)
│   ├── Hyperparameter (Training configuration)
│   ├── AnalysisMethods (Analysis tools)
│   └── PubChemSearch (Chemical search)
│
├── State Management
│   ├── Global State (React Context)
│   ├── Dataset State
│   ├── Model State
│   └── Analysis State
│
├── API Client Layer
│   ├── axios instance with interceptors
│   ├── API service modules
│   │   ├── datasetApi.ts
│   │   ├── modelApi.ts
│   │   ├── analysisApi.ts
│   │   └── pubchemApi.ts
│   └── Error handling
│
└── Utilities
    ├── Formatters
    ├── Validators
    └── Constants
```

**Key Technologies**:
- **React 18**: Component framework
- **TypeScript**: Type safety
- **Vite**: Build tool and dev server
- **Axios**: HTTP client
- **React Context**: State management (can scale to Redux/Zustand)

**Communication**:
- REST API calls to backend
- WebSocket (future) for real-time updates
- File uploads via multipart/form-data

---

### 2. API Gateway Layer (FastAPI)

```
backend/app/
├── API Layer (Routing & Validation)
│   ├── /api/v1/datasets
│   ├── /api/v1/ml-models
│   ├── /api/v1/analysis
│   ├── /api/v1/pubchem
│   └── /api/v1/visualizations
│
├── Middleware
│   ├── CORS Handler
│   ├── Authentication (JWT)
│   ├── Rate Limiting
│   ├── Request Logging
│   └── Error Handler
│
└── Request/Response Models
    └── Pydantic Schemas (Validation)
```

**Responsibilities**:
- Request validation
- Authentication/Authorization
- Route handling
- Response serialization
- Error handling
- OpenAPI documentation

---

### 3. Service Layer (Business Logic)

```
services/
├── Dataset Service
│   ├── Parse CSV/Excel files
│   ├── Validate data format
│   ├── Store in database
│   └── Data transformation
│
├── ML Service
│   ├── Model training orchestration
│   ├── Hyperparameter tuning
│   ├── Model evaluation
│   ├── Prediction pipeline
│   └── Model serialization
│
├── Analysis Service
│   ├── Brightgeo algorithm
│   ├── Carbon number analysis
│   ├── SMILES search
│   └── Result aggregation
│
├── PubChem Service
│   ├── API client
│   ├── Rate limiting
│   ├── Batch processing
│   ├── Response caching
│   └── Error handling
│
├── Visualization Service
│   ├── Chart generation (matplotlib)
│   ├── 2D structure drawing (RDKit)
│   ├── Image storage
│   └── Format conversion
│
└── Report Service
    ├── PDF generation
    ├── Data aggregation
    └── Template rendering
```

**Key Technologies**:
- **scikit-learn**: ML models
- **pandas/numpy**: Data processing
- **RDKit**: Chemistry operations
- **matplotlib/seaborn**: Visualization
- **PubChemPy**: PubChem API wrapper

---

### 4. Data Access Layer (CRUD)

```
crud/
├── Base CRUD Operations
│   ├── Create
│   ├── Read (with filtering)
│   ├── Update
│   ├── Delete
│   └── List (with pagination)
│
├── Specialized Operations
│   ├── Bulk insert (dataset rows)
│   ├── Complex queries (JSONB)
│   ├── Aggregations
│   └── Joins
│
└── Transaction Management
    ├── Commit/Rollback
    └── Connection pooling
```

**Key Technologies**:
- **SQLAlchemy 2.0**: ORM
- **Alembic**: Migrations
- **asyncpg**: Async PostgreSQL driver (optional)

---

### 5. Background Task Layer (Celery Workers)

```
tasks/
├── Training Tasks
│   ├── train_model.delay()
│   ├── hyperparameter_search.delay()
│   └── evaluate_model.delay()
│
├── Analysis Tasks
│   ├── run_brightgeo.delay()
│   ├── carbon_analysis.delay()
│   └── batch_predict.delay()
│
├── PubChem Tasks
│   ├── batch_inchikey_conversion.delay()
│   ├── batch_structure_drawing.delay()
│   └── boiling_point_prediction.delay()
│
└── Maintenance Tasks
    ├── cleanup_old_files.delay()
    ├── update_cache.delay()
    └── generate_reports.delay()
```

**Task Queue Architecture**:
```
API Request → Create Task → Add to Redis Queue
                                    ↓
                         Celery Worker picks up task
                                    ↓
                         Execute long-running operation
                                    ↓
                         Update database with progress
                                    ↓
                         Store results in database
```

**Key Technologies**:
- **Celery**: Task queue
- **Redis**: Message broker
- **Flower**: Monitoring UI

---

### 6. Data Layer

#### PostgreSQL Database

**Schema Organization**:
```
Elementary_db
├── Core Tables
│   ├── users
│   ├── datasets
│   ├── dataset_rows (partitioned by dataset_id)
│   └── compounds
│
├── ML Tables
│   ├── ml_models
│   ├── training_jobs
│   └── training_history
│
├── Analysis Tables
│   ├── analysis_jobs
│   ├── analysis_results (partitioned by job_id)
│   ├── brightgeo_analysis
│   └── carbon_number_analysis
│
├── Integration Tables
│   ├── pubchem_queries (cache)
│   ├── batch_conversion_jobs
│   └── conversion_results
│
└── System Tables
    ├── visualizations
    ├── reports
    └── background_tasks
```

**Indexing Strategy**:
- Primary keys: UUID (gen_random_uuid())
- Foreign keys: Indexed automatically
- JSONB columns: GIN indexes
- Timestamp columns: B-tree indexes
- Frequently queried columns: Composite indexes

**Partitioning**:
- `dataset_rows`: Range partition by dataset_id
- `analysis_results`: Range partition by analysis_job_id
- Improves query performance for large tables

#### Redis Cache

**Usage**:
```
Redis Structure
├── Cache
│   ├── pubchem:inchikey:{key} → SMILES (TTL: 30 days)
│   ├── dataset:stats:{id} → Statistics (TTL: 1 hour)
│   └── query:result:{hash} → Query cache (TTL: 5 min)
│
├── Task Queue
│   ├── celery:tasks (List)
│   ├── celery:results (Hash)
│   └── celery:task-meta:{task_id} (Hash)
│
└── Session Store (Future)
    └── session:{session_id} → User session (TTL: 24 hours)
```

---

## 🔄 Data Flow Architecture

### Flow 1: Dataset Upload and Storage

```
┌─────────┐     1. Upload CSV     ┌──────────┐
│ Browser │ ───────────────────→ │ FastAPI  │
└─────────┘                       └────┬─────┘
                                       │
                                       │ 2. Parse file
                                       ▼
                                ┌─────────────┐
                                │   Dataset   │
                                │   Service   │
                                └──────┬──────┘
                                       │
                                       │ 3. Validate
                                       ▼
                                ┌─────────────┐
                                │    CRUD     │
                                │   Layer     │
                                └──────┬──────┘
                                       │
                                       │ 4. Batch insert
                                       ▼
                            ┌─────────────────────┐
                            │    PostgreSQL       │
                            │                     │
                            │  datasets table     │
                            │  dataset_rows table │
                            │  (5000 rows)        │
                            └─────────────────────┘
```

**Steps**:
1. User uploads CSV file (multipart/form-data)
2. FastAPI receives file, stores in temp location
3. Dataset service parses CSV using pandas
4. Validates data format and types
5. Creates `datasets` record
6. Batch inserts rows into `dataset_rows` (JSONB)
7. Returns dataset_id and metadata
8. Deletes temp file

**Performance**: 10,000 rows → ~2-3 seconds

---

### Flow 2: Model Training

```
┌─────────┐  1. Start Training  ┌──────────┐
│ Browser │ ──────────────────→ │ FastAPI  │
└─────────┘                     └────┬─────┘
                                     │
                                     │ 2. Create job
                                     ▼
                              ┌──────────────┐
                              │   Database   │
                              │ training_jobs│
                              └──────────────┘
                                     │
                                     │ 3. Queue task
                                     ▼
                              ┌──────────────┐
                              │    Celery    │
                              │     Queue    │
                              └──────┬───────┘
                                     │
                                     │ 4. Pick up task
                                     ▼
                              ┌──────────────┐
                              │   Training   │
                              │    Worker    │
                              └──────┬───────┘
                                     │
                      ┌──────────────┼──────────────┐
                      │              │              │
                      ▼              ▼              ▼
                5. Load data   6. Grid search  7. Evaluate
                      │              │              │
                      └──────────────┴──────────────┘
                                     │
                                     │ 8. Serialize model
                                     ▼
                              ┌──────────────┐
                              │   Database   │
                              │  ml_models   │
                              │ (binary BYTEA)
                              └──────────────┘
                                     │
                                     │ 9. Update status
                                     ▼
┌─────────┐  10. Poll status  ┌──────────┐
│ Browser │ ←───────────────  │ FastAPI  │
└─────────┘                   └──────────┘
```

**Steps**:
1. User submits training configuration
2. API creates `training_jobs` record with status='queued'
3. Celery task `train_model.delay()` added to queue
4. Worker picks up task
5. Loads dataset from database
6. Performs grid search over hyperparameters
7. Evaluates each configuration
8. Picks best model, serializes with pickle
9. Stores binary in `ml_models.model_binary`
10. Updates status to 'completed'
11. Frontend polls for status updates

**Performance**: 5000 rows, k=1-10 → ~30-60 seconds

---

### Flow 3: Model Analysis

```
┌─────────┐  1. Run Analysis  ┌──────────┐
│ Browser │ ────────────────→ │ FastAPI  │
└─────────┘                   └────┬─────┘
                                   │
                                   │ 2. Create job
                                   ▼
                            ┌──────────────┐
                            │   Database   │
                            │ analysis_jobs│
                            └──────────────┘
                                   │
                                   │ 3. Queue task
                                   ▼
                            ┌──────────────┐
                            │   Analysis   │
                            │    Worker    │
                            └──────┬───────┘
                                   │
                    ┌──────────────┼──────────────┐
                    ▼              ▼              ▼
              Load model      Load dataset    Predict
              (from DB)       (from DB)       (batch)
                    │              │              │
                    └──────────────┴──────────────┘
                                   │
                                   │ Store results
                                   ▼
                            ┌──────────────┐
                            │   Database   │
                            │analysis_results
                            │  (JSONB)     │
                            └──────────────┘
                                   │
                                   ▼
┌─────────┐  Poll & Retrieve  ┌──────────┐
│ Browser │ ←─────────────── │ FastAPI  │
└─────────┘                   └──────────┘
```

---

### Flow 4: PubChem Batch Conversion

```
┌─────────┐  1. Batch Convert  ┌──────────┐
│ Browser │ ─────────────────→ │ FastAPI  │
└─────────┘                    └────┬─────┘
                                    │
                                    │ 2. Create job
                                    ▼
                             ┌──────────────┐
                             │   Database   │
                             │batch_conversion_jobs
                             └──────────────┘
                                    │
                                    │ 3. Queue task
                                    ▼
                             ┌──────────────┐
                             │   PubChem    │
                             │    Worker    │
                             └──────┬───────┘
                                    │
                     ┌──────────────┴──────────────┐
                     │                             │
                     ▼                             ▼
              For each InChiKey:            Check cache
                     │                             │
                     │                    ┌────────┴────────┐
                     │                    │                 │
                     │                    ▼                 ▼
                     │              Found in cache    Not in cache
                     │                    │                 │
                     │                    │                 ▼
                     │                    │          Call PubChem API
                     │                    │          (rate limited)
                     │                    │                 │
                     │                    └─────────┬───────┘
                     │                              │
                     │                              ▼
                     │                       Cache response
                     │                              │
                     └──────────────────────────────┤
                                                    │
                                                    ▼
                                        Store in compounds table
                                                    │
                                                    ▼
                                     Update conversion_results
                                                    │
                                                    ▼
┌─────────┐  Poll progress        ┌──────────┐
│ Browser │ ←─────────────────── │ FastAPI  │
└─────────┘  success: 950/1000   └──────────┘
```

---

## 🔐 Security Architecture

### Authentication & Authorization

```
┌─────────┐                    ┌──────────────┐
│ Browser │                    │   FastAPI    │
└────┬────┘                    └──────┬───────┘
     │                                │
     │ 1. Login (username/password)   │
     │────────────────────────────────►
     │                                │
     │                                │ 2. Verify credentials
     │                                │
     │                         ┌──────▼──────┐
     │                         │  PostgreSQL │
     │                         │ users table │
     │                         └──────┬──────┘
     │                                │
     │ 3. Return JWT token            │
     │◄────────────────────────────────
     │                                │
     │ 4. Store in localStorage       │
     │                                │
     │ 5. Subsequent requests         │
     │    Header: Authorization:      │
     │    Bearer <token>              │
     │────────────────────────────────►
     │                                │
     │                                │ 6. Validate JWT
     │                                │
     │                                │ 7. Extract user_id
     │                                │
     │                                │ 8. Check permissions
     │                                │
     │ 9. Return data                 │
     │◄────────────────────────────────
```

**Security Measures**:
1. **JWT Authentication**
   - Access token (15 min expiry)
   - Refresh token (7 days expiry)
   - Stored in httpOnly cookies or localStorage

2. **Password Security**
   - bcrypt hashing (12 rounds)
   - Minimum 8 characters
   - Complexity requirements

3. **API Security**
   - Rate limiting (1000 req/hour per user)
   - CORS configuration (whitelist origins)
   - SQL injection prevention (ORM)
   - XSS prevention (input sanitization)

4. **Data Security**
   - Row-level security (user owns datasets)
   - Encrypted connections (SSL/TLS)
   - Secrets management (environment variables)

---

## 📦 Deployment Architecture

### Development Environment

```
Developer Laptop
├── Frontend: npm run dev (localhost:3000)
├── Backend: uvicorn app.main:app --reload (localhost:8000)
├── MySQL: Docker container or local (localhost:3306)
├── Redis: Docker container (localhost:6379)
└── Celery Worker: celery -A app.tasks worker
```

**docker-compose.yml** for local development:
```yaml
version: '3.8'
services:
  mysql:
    image: mysql:8.0
    environment:
      MYSQL_DATABASE: Elementary_dev
      MYSQL_USER: Elementary
      MYSQL_PASSWORD: devpassword
      MYSQL_ROOT_PASSWORD: rootpassword
    ports:
      - "3306:3306"
    volumes:
      - mysql_data:/var/lib/mysql
    command: --default-authentication-plugin=mysql_native_password

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  # Optional: phpMyAdmin for database management
  phpmyadmin:
    image: phpmyadmin/phpmyadmin
    environment:
      PMA_HOST: mysql
      PMA_USER: Elementary
      PMA_PASSWORD: devpassword
    ports:
      - "8080:80"
    depends_on:
      - mysql

volumes:
  mysql_data:
```

---

### Production Environment (Cloud Deployment)

```
┌────────────────────────────────────────────────────────────────┐
│                         CLOUD PROVIDER                          │
│                    (AWS / GCP / Azure / DigitalOcean)          │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │                  Load Balancer (ALB/ELB)                  │ │
│  │  - SSL/TLS Termination                                    │ │
│  │  - Health Checks                                          │ │
│  │  - Auto-scaling trigger                                   │ │
│  └────────────────────┬─────────────────────────────────────┘ │
│                       │                                         │
│       ┌───────────────┴───────────────┐                        │
│       ▼                               ▼                        │
│  ┌─────────┐                    ┌─────────┐                   │
│  │ NGINX 1 │                    │ NGINX 2 │                   │
│  │ (Reverse│                    │ (Reverse│                   │
│  │  Proxy) │                    │  Proxy) │                   │
│  └────┬────┘                    └────┬────┘                   │
│       │                              │                         │
│       │                              │                         │
│  ┌────┴──────────────────────────────┴────┐                  │
│  │         FastAPI App Cluster             │                  │
│  │  ┌──────────┐  ┌──────────┐  ┌────────┐│                  │
│  │  │FastAPI 1 │  │FastAPI 2 │  │FastAPI3││                  │
│  │  │Container │  │Container │  │Container││                  │
│  │  └──────────┘  └──────────┘  └────────┘│                  │
│  │  - Kubernetes Pods or Docker Swarm     │                  │
│  │  - Auto-scaling (CPU > 70%)            │                  │
│  │  - Health checks: /api/health          │                  │
│  └─────────────────────┬───────────────────┘                  │
│                        │                                       │
│  ┌─────────────────────┴───────────────────┐                 │
│  │         Celery Worker Cluster            │                 │
│  │  ┌──────────┐  ┌──────────┐  ┌─────────┐│                 │
│  │  │ Worker 1 │  │ Worker 2 │  │ Worker 3││                 │
│  │  │(Training)│  │(Analysis)│  │(PubChem)││                 │
│  │  └──────────┘  └──────────┘  └─────────┘│                 │
│  │  - Dedicated worker types               │                 │
│  │  - Queue-based task distribution        │                 │
│  └─────────────────────────────────────────┘                 │
│                        │                                       │
│       ┌────────────────┼────────────────┐                     │
│       ▼                ▼                ▼                     │
│  ┌─────────┐    ┌──────────┐    ┌──────────┐                │
│  │PostgreSQL│    │  Redis   │    │  MinIO   │                │
│  │ Primary  │    │  Cluster │    │  (S3)    │                │
│  │          │    │          │    │          │                │
│  │          │    │ - Cache  │    │ - Images │                │
│  │          │    │ - Queue  │    │ - PDFs   │                │
│  └────┬────┘    └──────────┘    └──────────┘                │
│       │                                                        │
│       ▼                                                        │
│  ┌─────────┐                                                  │
│  │PostgreSQL│                                                  │
│  │ Replica  │                                                  │
│  │(Read-only)                                                  │
│  └─────────┘                                                  │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │              Monitoring & Logging                         │ │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐              │ │
│  │  │Prometheus│  │ Grafana  │  │   ELK    │              │ │
│  │  │(Metrics) │  │(Dashboards)│ │ (Logs)   │              │ │
│  │  └──────────┘  └──────────┘  └──────────┘              │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

**Deployment Strategy**:
1. **Containerization**: Docker containers for all services
2. **Orchestration**: Kubernetes (K8s) or Docker Swarm
3. **CI/CD**: GitHub Actions → Docker Registry → K8s deployment
4. **Database**: Managed PostgreSQL (RDS/Cloud SQL)
5. **Cache**: Managed Redis (ElastiCache/MemoryStore)
6. **Storage**: Object storage (S3/GCS/Azure Blob)

---

### Kubernetes Deployment (Example)

**Deployment Structure**:
```yaml
k8s/
├── namespace.yaml
├── configmap.yaml
├── secrets.yaml
├── postgres-statefulset.yaml
├── redis-deployment.yaml
├── fastapi-deployment.yaml
├── celery-deployment.yaml
├── nginx-deployment.yaml
├── ingress.yaml
└── hpa.yaml (Horizontal Pod Autoscaler)
```

**Key Components**:
- **Namespace**: `Elementary-prod`
- **Deployments**:
  - FastAPI: 3 replicas (min), 10 replicas (max)
  - Celery Workers: 2-5 replicas
  - NGINX: 2 replicas
- **StatefulSets**:
  - PostgreSQL: 1 primary + 1 replica
  - Redis: 3-node cluster
- **Services**:
  - LoadBalancer (external)
  - ClusterIP (internal)
- **Volumes**:
  - PersistentVolumeClaim for PostgreSQL
  - EmptyDir for temporary files

---

## 📊 Scalability Strategy

### Horizontal Scaling

**API Layer**:
- Stateless FastAPI instances
- Scale based on CPU/Memory (target: 70%)
- Load balancer distributes traffic

**Worker Layer**:
- Dedicated workers for different task types
- Training workers: CPU-intensive (c5.xlarge)
- Analysis workers: Memory-intensive (r5.large)
- Scale queue length (threshold: 100 tasks)

**Database Layer**:
- Read replicas for query distribution
- Connection pooling (max: 100 per instance)
- Partition large tables

### Vertical Scaling

**Database**:
- Start: db.t3.medium (2 vCPU, 4GB)
- Scale to: db.r5.2xlarge (8 vCPU, 64GB)

**Redis**:
- Start: cache.t3.micro (2GB)
- Scale to: cache.r5.large (16GB)

### Performance Targets

| Metric | Target |
|--------|--------|
| API Response Time | < 200ms (95th percentile) |
| Dataset Upload | < 5s for 10k rows |
| Model Training | < 2 min for 5k rows, k=1-10 |
| Analysis | < 30s for 5k predictions |
| Concurrent Users | 100+ |
| Database Queries | < 100ms (avg) |

---

## 🔧 Technology Stack Summary

### Frontend
| Component | Technology | Version |
|-----------|------------|---------|
| Framework | React | 18.2.0 |
| Language | TypeScript | 5.2+ |
| Build Tool | Vite | 5.0+ |
| HTTP Client | Axios | 1.6+ |
| State | React Context | Built-in |

### Backend
| Component | Technology | Version |
|-----------|------------|---------|
| Framework | FastAPI | 0.109+ |
| Language | Python | 3.10+ |
| ORM | SQLAlchemy | 2.0+ |
| Validation | Pydantic | 2.5+ |
| Task Queue | Celery | 5.3+ |
| ASGI Server | Uvicorn | 0.27+ |

### Machine Learning
| Component | Technology | Version |
|-----------|------------|---------|
| ML Library | scikit-learn | 1.4+ |
| Chemistry | RDKit | 2023.9+ |
| Data Processing | pandas | 2.2+ |
| Numerical | numpy | 1.26+ |
| Visualization | matplotlib | 3.8+ |

### Data Layer
| Component | Technology | Version |
|-----------|------------|---------|
| Database | PostgreSQL | 15+ |
| Cache | Redis | 7+ |
| Storage | MinIO/S3 | Latest |

### DevOps
| Component | Technology | Version |
|-----------|------------|---------|
| Container | Docker | 24+ |
| Orchestration | Kubernetes | 1.28+ |
| CI/CD | GitHub Actions | - |
| Monitoring | Prometheus | 2.45+ |
| Visualization | Grafana | 10+ |

---

## 🔍 Monitoring & Observability

### Metrics to Track

**Application Metrics**:
- Request rate (req/sec)
- Response time (p50, p95, p99)
- Error rate (4xx, 5xx)
- Active users
- Task queue length
- Worker utilization

**Database Metrics**:
- Connection pool usage
- Query duration
- Slow queries (>1s)
- Cache hit rate
- Database size

**Business Metrics**:
- Datasets uploaded
- Models trained
- Analyses completed
- API calls to PubChem

### Logging Strategy

**Log Levels**:
- ERROR: Application errors, exceptions
- WARNING: Deprecated features, slow queries
- INFO: User actions, task completions
- DEBUG: Detailed execution flow (dev only)

**Log Aggregation**:
```
Application Logs → Fluentd → Elasticsearch → Kibana
                              ↓
                        Alerting (Slack/Email)
```

---

## 🚀 Migration Path (From File-based to Database)

### Phase 1: Dual Mode (Weeks 1-2)
- Support both file storage and database
- Migrate existing files to database
- A/B test performance

### Phase 2: Database Primary (Weeks 3-4)
- Make database the primary storage
- Files only for temporary uploads
- Monitor performance

### Phase 3: File Removal (Week 5)
- Remove file-based code paths
- Cleanup temp directories
- Document migration

---

## 📝 API Versioning Strategy

**URL-based Versioning**:
```
/api/v1/datasets    (Current)
/api/v2/datasets    (Future with breaking changes)
```

**Backwards Compatibility**:
- Maintain v1 for 12 months after v2 release
- Deprecation warnings in headers
- Migration guides in documentation

---

## 🎯 Future Enhancements

1. **Real-time Collaboration**
   - WebSocket for live updates
   - Multi-user dataset editing
   - Shared analysis sessions

2. **Advanced ML**
   - Neural network models
   - AutoML capabilities
   - Transfer learning

3. **Mobile App**
   - React Native mobile client
   - Offline mode with sync

4. **API Gateway**
   - Kong or AWS API Gateway
   - Advanced rate limiting
   - API key management

5. **Microservices Split**
   - Separate ML service
   - Separate PubChem service
   - Service mesh (Istio)

---

## 📋 Architecture Decision Records (ADRs)

### ADR-001: Database-Centric Architecture
**Decision**: Store all data in PostgreSQL instead of files
**Rationale**: Better data integrity, querying, and scalability
**Trade-offs**: Increased database size, complex JSONB queries

### ADR-002: Celery for Background Tasks
**Decision**: Use Celery + Redis for async processing
**Rationale**: Mature, scalable, monitoring tools available
**Alternative**: FastAPI BackgroundTasks (simpler but less scalable)

### ADR-003: JSONB for Flexible Data
**Decision**: Use JSONB for dataset rows
**Rationale**: Flexible schema, no migrations for new columns
**Trade-offs**: Slightly slower than native columns, requires GIN indexes

### ADR-004: Monolithic Backend (Initially)
**Decision**: Single FastAPI application with service layer
**Rationale**: Faster development, easier deployment
**Future**: Split into microservices when needed

---

This architecture provides a solid foundation for the Elementary application with clear separation of concerns, scalability, and maintainability.
