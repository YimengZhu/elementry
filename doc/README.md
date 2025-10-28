# Elementary Documentation

This folder contains the comprehensive documentation for the Elementary ChromAI GC×GC project.

## 📚 Documentation Files

### [ARCHITECTURE.md](./ARCHITECTURE.md)
**Comprehensive Architecture Plan**
- System architecture overview
- Technology stack details
- Component architecture
- Data flow diagrams
- Security architecture
- Deployment strategies
- Scalability considerations
- Monitoring & observability
- Future enhancements

### [BACKEND_PLAN.md](./BACKEND_PLAN.md)
**Backend Implementation Plan**
- Database-centric architecture
- Database schema design
- Backend implementation details
- API endpoints specification
- Data flow examples
- Implementation checklist
- Performance considerations
- Security considerations
- Dependencies

## 🎯 Project Overview

**Elementary** is a full-stack web application for comprehensive two-dimensional gas chromatography (GC×GC) analysis with machine learning capabilities.

### Key Features
- **Dataset Management**: Upload and parse CSV/Excel files
- **Machine Learning**: Model training with hyperparameter optimization
- **Analysis Methods**: Brightgeo algorithm, carbon number analysis
- **PubChem Integration**: Chemical database integration
- **Visualization**: Charts and molecular structure drawing
- **Background Processing**: Async task processing with Celery

### Technology Stack
- **Frontend**: React 18 + TypeScript + Vite
- **Backend**: FastAPI + Python 3.10+
- **Database**: MySQL (with JSON support)
- **Cache**: Redis
- **ML**: scikit-learn, pandas, numpy
- **Chemistry**: RDKit, PubChemPy

## 🚀 Quick Start

See the main [README.md](../README.md) for setup instructions.

## 📖 Additional Resources

- [Main Project README](../README.md)
- [Frontend Documentation](../frontend/README.md)
- [Backend Documentation](../backend/README.md)
- [API Documentation](http://localhost:8000/api/v1/docs) (when running)

---

*This documentation is maintained as part of the Elementary project. For questions or contributions, please refer to the main project repository.*
