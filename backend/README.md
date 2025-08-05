# 🐍 String Calculator Backend

## 🚀 FastAPI Backend Implementation

This is the backend implementation of the String Calculator using **FastAPI** with strict **Test-Driven Development (TDD)** methodology.

### 🏗️ Architecture

```
backend/
├── 📦 app/
│   ├── 🧮 string_calculator.py    # Core calculator logic (SOLID principles)
│   ├── ⚠️ exceptions.py           # Custom exception handling
│   └── 🌐 main.py                 # FastAPI application & endpoints
├── 🧪 tests/
│   ├── 🧮 test_string_calculator.py  # Calculator tests (37 tests)
│   └── 🌐 test_api.py                # API endpoint tests (16 tests)
├── 📋 requirements.txt            # Python dependencies
└── ⚙️ pyproject.toml             # Project configuration
```

### ✨ Features

- 🧮 **Complete String Calculator**: All 9 iterations of the kata
- 🚀 **High-Performance API**: FastAPI with async support
- 🔒 **Input Validation**: Pydantic models for type safety
- 🌐 **CORS Support**: Frontend integration ready
- 📖 **Auto Documentation**: OpenAPI/Swagger docs
- 🏥 **Health Monitoring**: Health check endpoint
- 🛡️ **Error Handling**: Comprehensive exception management

### 🧪 Testing

**53 Total Tests** with 100% coverage:
- ✅ 37 String Calculator tests (all iterations)
- ✅ 16 API endpoint tests (integration)

```bash
# Run all tests
python -m pytest tests/ -v

# Run with coverage
python -m pytest tests/ --cov=app --cov-report=html
```

### 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run development server
uvicorn app.main:app --reload

# Access API documentation
open http://localhost:8000/docs
```

### 📚 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API information |
| `/health` | GET | Health check |
| `/calculate` | POST | String calculator |

### 🎯 TDD Implementation

Each iteration was implemented with strict RED-GREEN-REFACTOR cycles:

1. 🔴 **RED**: Write failing tests
2. 🟢 **GREEN**: Minimal implementation
3. 🔵 **REFACTOR**: Clean, maintainable code

All commits follow the TDD convention with proper phase identification.
