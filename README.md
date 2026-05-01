# 🤖 IBM Bob: The Code Modernization Agent

> **Accelerate your software development with trusted AI**

An intelligent AI-powered assistant that analyzes, modernizes, and secures your Python codebase. Built for the IBM Dev Day Hackathon, Bob combines static analysis with AI-driven insights to help developers write better, safer code.

---

## 📋 Problem Statement

Legacy codebases present significant challenges for modern development teams:

- **Security Vulnerabilities**: Hardcoded credentials, SQL injection risks, and unsafe practices lurk in aging code
- **Technical Debt**: Outdated patterns and deprecated features slow down development
- **Documentation Gaps**: Missing or incomplete docstrings make maintenance difficult
- **Modernization Overhead**: Manually updating code to leverage new Python features is time-consuming
- **Compliance Risks**: Security audits reveal vulnerabilities that could have been caught earlier

**The Cost**: Organizations spend countless hours on code reviews, security patches, and refactoring—time that could be spent building new features.

---

## 💡 Solution

**IBM Bob** is an AI-powered code modernization agent that automatically:

1. **🔍 Scans** your Python code for security vulnerabilities and anti-patterns
2. **📝 Documents** your code by generating comprehensive docstrings
3. **🔧 Fixes** issues by suggesting or applying modern Python best practices
4. **🛡️ Secures** your codebase by identifying and flagging security risks

Bob uses advanced pattern matching, AST (Abstract Syntax Tree) analysis, and AI-driven insights to provide actionable recommendations in seconds—not hours.

---

## ✨ Key Features

### 🛡️ Security Analysis
- **Hardcoded Credentials Detection**: Identifies passwords, API keys, and secrets in code
- **SQL Injection Prevention**: Detects unsafe query construction patterns
- **Command Injection Protection**: Flags dangerous use of `eval()`, `exec()`, and `os.system()`
- **Unsafe Deserialization**: Warns about pickle and unsafe YAML loading
- **Weak Cryptography**: Identifies MD5/SHA1 usage and recommends stronger algorithms
- **Path Traversal Detection**: Catches potential directory traversal vulnerabilities
- **File Permission Auditing**: Flags overly permissive file access settings

### 💡 Modernization Suggestions
- **Type Hints**: Encourages PEP 484 type annotations for better IDE support
- **F-Strings**: Recommends modern string formatting over `%` and `.format()`
- **Union Operators**: Suggests `Type | None` instead of `Optional[Type]` (Python 3.10+)
- **Match/Case Statements**: Identifies opportunities for structural pattern matching
- **List Comprehensions**: Recommends concise alternatives to loops
- **Walrus Operator**: Suggests `:=` for assignment expressions (Python 3.8+)
- **Dict Merge Operators**: Recommends `|` for dictionary merging (Python 3.9+)
- **Pathlib Usage**: Encourages `pathlib.Path` over `os.path`
- **Context Managers**: Ensures proper resource management with `with` statements

### 📝 Automatic Documentation
- **Google-Style Docstrings**: Generates comprehensive function documentation
- **Parameter Extraction**: Automatically documents function arguments
- **Return Type Documentation**: Identifies and documents return values
- **Class Documentation**: Creates docstrings for class definitions

### 🪄 Agentic Fixes (UI Feature)
- **One-Click Refactoring**: Automatically applies security and modernization fixes
- **Download Fixed Code**: Export refactored code instantly
- **Visual Feedback**: See before/after comparisons in the Streamlit UI

---

## 🛠️ Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Backend API** | FastAPI | High-performance REST API for code analysis |
| **Frontend UI** | Streamlit | Interactive web interface for code submission |
| **Validation** | Pydantic | Request/response data validation |
| **Server** | Uvicorn | ASGI server for FastAPI |
| **Containerization** | Docker | Portable deployment with Python 3.11 |
| **AI Agent** | IBM Bob | Core analysis and modernization engine |

### Why These Technologies?

- **FastAPI**: Automatic API documentation, async support, and excellent performance
- **Streamlit**: Rapid UI development with Python—no JavaScript required
- **Docker**: Consistent environments across development and production
- **Python 3.11**: Latest features, improved performance, and better error messages

---

## 🚀 Getting Started

### Prerequisites

- Python 3.11 or higher
- Docker (optional, for containerized deployment)
- pip (Python package manager)

### Installation

#### Option 1: Local Development

1. **Clone the repository**
```bash
git clone <repository-url>
cd bob-python-app
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Start the FastAPI backend**
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

4. **In a new terminal, start the Streamlit UI**
```bash
streamlit run ui.py
```

5. **Access the application**
   - Streamlit UI: http://localhost:8501
   - FastAPI Docs: http://localhost:8000/docs
   - API Status: http://localhost:8000/status

#### Option 2: Docker Deployment

1. **Build the Docker image**
```bash
docker build -t bob-api .
```

2. **Run the container**
```bash
docker run -p 8000:8000 bob-api
```

3. **Run Streamlit separately** (or extend Dockerfile)
```bash
streamlit run ui.py
```

4. **Access the API**
   - API: http://localhost:8000
   - Interactive Docs: http://localhost:8000/docs

---

## 📖 Usage Guide

### Using the Streamlit UI

1. **Open the UI** at http://localhost:8501
2. **Check System Status** in the sidebar (should show "✅ Bob API is Online")
3. **Paste your Python code** into the text area
4. **Click "🚀 Analyze with Bob"** to get instant feedback
5. **Review Results** across three columns:
   - 🛡️ Security Report
   - 💡 Modernization Suggestions
   - 📝 Generated Docstring
6. **Optional**: Click "🪄 Fix all issues with Bob" for automatic refactoring

### Using the API Directly

#### Check Status
```bash
curl http://localhost:8000/status
```

**Response:**
```json
{
  "status": "Bob is online"
}
```

#### Analyze Code
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "code_snippet": "password = \"admin123\"\nquery = \"SELECT * FROM users WHERE id = \" + user_id"
  }'
```

**Response:**
```json
{
  "security_report": [
    "⚠️ Hardcoded credentials detected - Store sensitive data in environment variables or secure vaults",
    "🔴 Potential SQL injection vulnerability - Use parameterized queries or ORM"
  ],
  "modernization_suggestions": [
    "💡 Add type hints for better code clarity and IDE support (PEP 484)",
    "💡 Use f-strings for more readable string formatting (Python 3.6+)"
  ],
  "generated_docstring": "\"\"\"\\nCode snippet documentation.\\n\\nThis code performs specific operations.\\n\"\"\""
}
```

### Using Python Requests

```python
import requests

# Analyze code
code = """
def login(username, password):
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    return query
"""

response = requests.post(
    "http://localhost:8000/analyze",
    json={"code_snippet": code}
)

result = response.json()
print("Security Issues:", result['security_report'])
print("Modernization Tips:", result['modernization_suggestions'])
print("Generated Docstring:", result['generated_docstring'])
```

---

## 📁 Project Structure

```
bob-python-app/
├── main.py              # FastAPI backend with analysis logic
├── ui.py                # Streamlit frontend interface
├── requirements.txt     # Python dependencies
├── Dockerfile          # Container configuration
├── .dockerignore       # Docker build exclusions
└── README.md           # This file
```

### File Descriptions

- **`main.py`**: Core FastAPI application with security analysis, modernization suggestions, and docstring generation
- **`ui.py`**: Streamlit web interface for interactive code analysis
- **`requirements.txt`**: Python package dependencies (FastAPI, Uvicorn, Pydantic, Streamlit)
- **`Dockerfile`**: Multi-stage Docker build with Python 3.11, non-root user, and health checks
- **`.dockerignore`**: Optimizes Docker builds by excluding unnecessary files

---

## 🔌 API Endpoints

### `GET /`
Root endpoint with API information and available endpoints.

### `GET /status`
Health check endpoint.

**Response:**
```json
{
  "status": "Bob is online"
}
```

### `POST /analyze`
Analyze Python code for security issues, modernization opportunities, and generate documentation.

**Request Body:**
```json
{
  "code_snippet": "string"
}
```

**Response:**
```json
{
  "security_report": ["string"],
  "modernization_suggestions": ["string"],
  "generated_docstring": "string"
}
```

### `POST /fix` (Planned)
Automatically fix security and modernization issues.

**Request Body:**
```json
{
  "code_snippet": "string"
}
```

**Response:**
```json
{
  "fixed_code": "string"
}
```

---

## 🧪 Example Analysis

### Input Code
```python
def login(username, password):
    password = "admin123"
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    return query
```

### Bob's Analysis

**🛡️ Security Report:**
- ⚠️ Hardcoded credentials detected - Store sensitive data in environment variables or secure vaults
- 🔴 Potential SQL injection vulnerability - Use parameterized queries or ORM

**💡 Modernization Suggestions:**
- 💡 Add type hints for better code clarity and IDE support (PEP 484)
- 💡 Use f-strings for more readable string formatting (Python 3.6+)

**📝 Generated Docstring:**
```python
"""
Login function.

Args:
    username: Description of username
    password: Description of password

Returns:
    Description of return value
"""
```

---

## 🐳 Docker Configuration

The Dockerfile includes:
- **Python 3.11 slim base image** for optimal size
- **Non-root user** (`bob`) for security
- **Layer caching optimization** for faster builds
- **Health check** endpoint monitoring
- **Environment variables** for Python optimization

Build and run:
```bash
docker build -t bob-api .
docker run -p 8000:8000 bob-api
```

---

## 🤝 Contributing

This project was built for the IBM Dev Day Hackathon. Contributions, issues, and feature requests are welcome!

### Development Setup

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is provided as-is for educational and development purposes.

---

## 🙏 Acknowledgments

- Built for **IBM Dev Day Hackathon**
- Powered by **FastAPI** and **Streamlit**
- Inspired by the need for better code security and modernization tools

---

## 📞 Support

For questions or issues:
- Open an issue on GitHub
- Check the [FastAPI documentation](https://fastapi.tiangolo.com/)
- Review the [Streamlit documentation](https://docs.streamlit.io/)

---

<div align="center">

**Made with ❤️ by the Bob Team**

*Hackathon Build: IBM Dev Day - Bob Edition*

</div>