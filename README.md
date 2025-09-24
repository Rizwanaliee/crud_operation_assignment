# Product Management API

A modern, high-performance RESTful API built with FastAPI for comprehensive product management operations. This service provides complete CRUD functionality with enterprise-grade features including database migrations, comprehensive testing, and production-ready containerization.

## 🚀 Key Capabilities

- **Complete Product Lifecycle Management** - Full CRUD operations with advanced querying
- **Enterprise Database Support** - Robust migrations using Alembic with SQLite/PostgreSQL compatibility  
- **Interactive API Documentation** - Auto-generated Swagger UI and ReDoc interfaces
- **Production-Ready Containerization** - Docker and Docker Compose support
- **Comprehensive Testing Suite** - Unit and integration tests with pytest framework
- **Advanced Analytics** - Product statistics and status-based reporting
- **API Security** - Built-in authentication middleware

## 🛠 Technology Foundation

| Component | Technology |
|-----------|-----------|
| **Web Framework** | FastAPI (Python 3.9+) |
| **Database Layer** | SQLAlchemy ORM |
| **Migration Engine** | Alembic |
| **Testing Framework** | pytest + httpx |
| **Containerization** | Docker & Docker Compose |
| **Documentation** | OpenAPI/Swagger |

## 📋 Prerequisites

Before getting started, ensure you have:

- **Python 3.9+** installed on your system
- **pip** package manager
- **Virtual environment** capabilities (`venv` or similar)
- **Docker** (optional, for containerized deployment)
- **Git** for version control

## ⚡ Quick Start Guide

### 1. Repository Setup
```bash
# Clone the repository
git clone <your-repository-url>
cd FastAPI-CRUD-Service
```

### 2. Environment Configuration
```bash
# Create and activate virtual environment
python3 -m venv product_api_env
source product_api_env/bin/activate  # macOS/Linux
# product_api_env\Scripts\activate   # Windows
```

### 3. Dependency Installation
```bash
# Install required packages
pip install -r requirements.txt
```

### 4. Database Initialization
```bash
# Execute database migrations
alembic upgrade head
```

### 5. Application Launchfix
```bash
# Start the development server
SECRET_API_KEY=your-secure-api-key uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 6. API Exploration
Once the server is running, explore the API through:
- **Interactive Documentation**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **Alternative Documentation**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)
- **Health Monitoring**: [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)

## 📊 API Reference

### Product Operations
| Method | Endpoint | Description | Parameters |
|--------|----------|-------------|------------|
| `POST` | `/products/` | Create new product | Request body with product data |
| `GET` | `/products/` | Retrieve product list | `skip`, `limit`, `status` (query params) |
| `GET` | `/products/{id}` | Fetch specific product | `id` (path parameter) |
| `PUT` | `/products/{id}` | Update existing product | `id` (path), request body |
| `DELETE` | `/products/{id}` | Remove product | `id` (path parameter) |
| `GET` | `/products/total_products/count` | Get analytics by status | None |

### System Operations
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | System health check |

## 📝 Data Model

### Product Entity Structure
```json
{
  "id": 1,
  "name": "Professional Laptop",
  "brand": "TechCorp",
  "description": "High-performance business laptop with advanced features",
  "status": "available",
  "created_at": "2024-09-24T10:30:00Z"
}
```

### Available Status Values
- `available` - Product ready for purchase
- `out_of_stock` - Temporarily unavailable
- `discontinued` - No longer offered

## 🧪 Quality Assurance

Execute the comprehensive test suite:

```bash
# Run all tests with verbose output
PYTHONPATH=. pytest tests/ -v

# Run specific test categories
pytest tests/test_business_logic.py -v      # Unit tests
pytest tests/test_api_integration.py -v    # Integration tests
```

## 🐳 Container Deployment

### Development Environment
```bash
# Build and launch services
docker-compose up --build

# Run in detached mode
docker-compose up -d --build
```

### Production Deployment
```bash
# Use production configuration
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up --build
```

## 🔧 Advanced Configuration

### Environment Variables
- `SECRET_API_KEY` - API authentication key (required)
- `DATABASE_URL` - Database connection string (optional, defaults to SQLite)
- `DEBUG_MODE` - Enable debug logging (optional, default: false)

### Performance Tuning
- Configure connection pooling in `database.py`
- Adjust worker processes for production deployment
- Implement caching strategies for frequently accessed data

## 🤝 Development Workflow

We welcome contributions! Please follow these guidelines:

1. **Fork** the repository and create a feature branch
2. **Implement** your changes with appropriate tests
3. **Ensure** all tests pass and code follows style guidelines
4. **Submit** a pull request with detailed description

### Code Quality Standards
- Follow PEP 8 style guidelines
- Maintain test coverage above 90%
- Include comprehensive docstrings
- Use type hints for better code clarity

## 📄 Legal Information

This project is distributed under the **MIT License**, providing maximum flexibility for both personal and commercial use.

---

**Built with ❤️ using FastAPI** | **Ready for Production Deployment**

*This comprehensive API service demonstrates modern Python web development practices with enterprise-grade architecture and deployment strategies.*