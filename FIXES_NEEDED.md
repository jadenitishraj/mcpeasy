# Quick Fixes for MCPEasy

## Issues to Fix Before Publishing

### 1. Fix License Format Warning in pyproject.toml

**Current:**
```toml
license = {text = "MIT"}
classifiers = [
    ...
    "License :: OSI Approved :: MIT License",
    ...
]
```

**Updated:**
```toml
license = "MIT"
classifiers = [
    ...
    # Remove: "License :: OSI Approved :: MIT License",
    ...
]
```

### 2. Update Author Information

**File:** `pyproject.toml` and `mcpeasy/__init__.py`

**Action Required:**
- Replace `"Your Name"` with your actual name
- Replace `"your.email@example.com"` with your actual email
- Update `__author__` in `__init__.py`

### 3. Update Repository URLs

**Files to update:**
- `pyproject.toml` (lines 41-44)
- `README.md` (lines 202, 235-238)

**Replace:**
- `yourusername` → your actual GitHub username

### 4. Add .gitignore (if not already present)

Create `.gitignore` with:
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
env/
ENV/

# Testing
.pytest_cache/
.coverage
htmlcov/

# IDEs
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
```

### 5. Enhanced README Badges

Add these badges to README.md (after publishing):

```markdown
[![PyPI version](https://badge.fury.io/py/mcpeasy.svg)](https://badge.fury.io/py/mcpeasy)
[![Downloads](https://pepy.tech/badge/mcpeasy)](https://pepy.tech/project/mcpeasy)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
```

## Commands to Run

```bash
# 1. Apply the fixes to pyproject.toml (see section below)

# 2. Clean previous builds
rm -rf dist/ build/ *.egg-info/

# 3. Rebuild
source venv/bin/activate
python -m build

# 4. Check the build
twine check dist/*

# 5. Test on TestPyPI
twine upload --repository testpypi dist/*

# 6. Test installation from TestPyPI
pip install --index-url https://test.pypi.org/simple/ mcpeasy

# 7. If all good, publish to real PyPI
twine upload dist/*
```

## Apply These Fixes Now

Run this script to apply automated fixes:

```python
# fix_project.py
import re

def fix_pyproject_toml():
    """Fix pyproject.toml license format."""
    with open('pyproject.toml', 'r') as f:
        content = f.read()
    
    # Fix license format
    content = content.replace('license = {text = "MIT"}', 'license = "MIT"')
    
    # Remove deprecated classifier
    content = content.replace(
        '    "License :: OSI Approved :: MIT License",\n',
        ''
    )
    
    with open('pyproject.toml', 'w') as f:
        f.write(content)
    
    print("✅ Fixed pyproject.toml")

if __name__ == "__main__":
    fix_pyproject_toml()
```

Run with:
```bash
python fix_project.py
```
