# Eduora AI - Quick Start Guide

Get started with Eduora AI in 5 minutes!

## ⚡ Quick Setup

### 1. **Clone and Install** (2 minutes)
```bash
# Navigate to project
cd Eduora_AI

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. **Configure Environment** (1 minute)
```bash
# Copy environment template
cp .env.example .env

# For development, defaults are fine
# For email delivery, update .env with SMTP credentials
```

### 3. **Initialize Database** (1 minute)
```bash
# Create database tables (not yet fully implemented)
# python -c "from src.database import DatabaseQueries; DatabaseQueries().init_db()"
```

### 4. **Verify Installation** (1 minute)
```bash
# Test that modules can be imported
python -c "from src.discovery import SourceManager; from src.ranking import OpportunityRanker; print('✅ All modules imported successfully!')"

# Run tests
pytest tests/unit/ -v
```

## 📚 Module Quick Reference

| Module | Purpose | Key Class | Status |
|--------|---------|-----------|--------|
| **discovery** | Find opportunities | `OpportunityScraper` | 🟡 Skeleton |
| **normalization** | Standardize data | `DataStandardizer` | 🟡 Skeleton |
| **classification** | Extract with AI | `OpportunityClassifier` | 🟡 Skeleton |
| **ranking** | Personalize for users | `OpportunityRanker` | 🟡 Skeleton |
| **reporting** | Generate reports | `ReportGenerator` | 🟡 Skeleton |
| **delivery** | Send to users | `DeliveryDispatcher` | 🟡 Skeleton |
| **database** | Store & retrieve | `DatabaseQueries` | 🟡 Skeleton |
| **utils** | Common helpers | Various | ✅ Ready |

## 🎯 Your First Task

### Option A: Run the Application
```bash
python main.py
```
Expected output:
```
INFO:__main__:Starting Eduora AI...
INFO:__main__:Configuration loaded from environment
INFO:__main__:Initializing modules...
INFO:__main__:All modules initialized successfully
INFO:__main__:Ready to process opportunities
```

### Option B: Write a Unit Test
Create `tests/unit/test_hello.py`:
```python
import pytest
from src.discovery import SourceManager

def test_source_manager_init():
    """Test SourceManager can be initialized."""
    manager = SourceManager()
    assert manager.sources == {}

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
```

Run it:
```bash
pytest tests/unit/test_hello.py -v
```

### Option C: Explore the Code
```bash
# View discovery module
cat src/discovery/__init__.py
cat src/discovery/scrapers.py

# View test structure
ls -la tests/unit/
ls -la tests/integration/
```

## 🔧 Development Workflow

### 1. Create a Feature Branch
```bash
git checkout -b feature/my-feature
```

### 2. Implement Your Module
Edit files in `src/`, adding implementation to placeholder classes.

### 3. Write Tests
Create tests in `tests/unit/` for your code.

### 4. Run Quality Checks
```bash
# Format code
black src/

# Check code quality
flake8 src/

# Type checking
mypy src/

# Run tests
pytest tests/
```

### 5. Commit and Push
```bash
git add .
git commit -m "Add feature: description"
git push origin feature/my-feature
```

## 📖 Key Files to Read

1. **[SKELETON_GUIDE.md](SKELETON_GUIDE.md)** - Complete structure explanation
2. **[ARCHITECTURE.md](ARCHITECTURE.md)** - System architecture overview
3. **[config/settings.py](config/settings.py)** - Configuration options
4. **[src/utils/constants.py](src/utils/constants.py)** - Application constants

## 🚀 Common Commands

```bash
# Run application
python main.py

# Run all tests
pytest

# Run tests with coverage
pytest --cov=src

# Run specific test file
pytest tests/unit/test_utils.py -v

# Run specific test
pytest tests/unit/test_utils.py::test_function_name -v

# Format code
black src/ config/ tests/

# Check code style
flake8 src/ config/ tests/

# Type checking
mypy src/

# Clean up
find . -type d -name __pycache__ -exec rm -rf {} +
find . -type f -name "*.pyc" -delete
```

## 📁 Project Layout

```
Eduora_AI/
├── src/                   # Main code (8 modules)
├── tests/                 # Tests (unit + integration)
├── config/               # Configuration
├── data/                 # Data storage (raw, processed, cache)
├── logs/                 # Application logs
├── reports/              # Generated reports
├── docs/                 # Documentation
├── main.py              # Entry point
├── requirements.txt      # Dependencies
├── setup.py             # Installation script
└── README.md            # Project overview
```

## ❓ Troubleshooting

### Import Error: "No module named 'src'"
```bash
# Make sure you're in the project root directory
cd Eduora_AI

# Add src to PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

### Database Error
```bash
# Ensure data/ directory exists
mkdir -p data/{raw,processed,cache}

# Check SQLite
sqlite3 data/eduora_dev.db ".tables"
```

### Missing Dependencies
```bash
# Reinstall all dependencies
pip install -r requirements.txt --force-reinstall

# Check installation
pip list | grep -E "(langchain|scrapy|playwright|weasyprint)"
```

## 📞 Next Steps

1. **Read [SKELETON_GUIDE.md](SKELETON_GUIDE.md)** for detailed module descriptions
2. **Pick a module** to implement (start with discovery or utils)
3. **Write tests** before implementation
4. **Implement** the module functionality
5. **Create PR** for code review
6. **Deploy** and monitor

## 🎓 Learning Resources

- **LangGraph**: https://langchain-ai.github.io/langgraph/
- **Scrapy**: https://docs.scrapy.org/
- **Playwright**: https://playwright.dev/python/
- **ChromaDB**: https://docs.trychroma.com/
- **SQLAlchemy**: https://docs.sqlalchemy.org/
- **Pydantic**: https://docs.pydantic.dev/

## ✨ Tips & Best Practices

1. **Always write tests first** (TDD approach)
2. **Use type hints** for better code quality
3. **Add docstrings** to all functions
4. **Follow PEP 8** style guidelines
5. **Log important operations** for debugging
6. **Keep modules focused** on single responsibility
7. **Use constants** instead of magic strings
8. **Handle errors gracefully** with try-except

## 🆘 Need Help?

- Check [SKELETON_GUIDE.md](SKELETON_GUIDE.md) for detailed documentation
- Review [ARCHITECTURE.md](ARCHITECTURE.md) for system design
- Look at placeholder code for examples
- Check existing tests for patterns
- Run with `-v` flag for verbose output

---

**Happy coding! 🚀**
