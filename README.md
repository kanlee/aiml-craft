# Interview Practice Application

A comprehensive Python-based application for practicing coding interviews including LeetCode problems, ML coding questions, and system design problems.

## 🚀 Features

### 💻 LeetCode Practice
- Custom coding problems with detailed descriptions
- Real-time code execution with multiple test cases
- Syntax-highlighted code editor
- Instant feedback on solution correctness
- Execution time tracking

### 🤖 ML Coding Questions  
- Machine learning algorithm implementations
- Data science problems
- Support for NumPy/Pandas operations
- Performance evaluation metrics

### 🏗️ System Design
- High-level architecture problems
- Scalability and design pattern questions
- Text-based solution interface
- Reference architectures and examples

### 📊 Progress Tracking
- Comprehensive statistics and analytics
- Success rate tracking by difficulty/type
- Attempt history and timeline
- Interactive charts and visualizations
- Personal performance insights

## 🛠️ Quick Start

### Option 1: Use the start script (Recommended)
```bash
# Install dependencies
pip install -r requirements.txt

# Start both backend and frontend with sample data
./start.sh
```

### Option 2: Manual setup
```bash
# Install dependencies
pip install -r requirements.txt

# Start backend server
cd backend
python main.py &

# In another terminal, start frontend
cd frontend
streamlit run app.py

# Optional: Create sample problems
python create_sample_problems.py
```

The application will be available at:
- **Frontend**: http://localhost:8501
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 📁 Project Structure

```
aiml-craft/
├── backend/                 # FastAPI backend
│   ├── main.py             # API server entry point
│   ├── database.py         # SQLAlchemy database models
│   ├── routes/             # API endpoints
│   │   ├── problems.py     # Problem CRUD operations
│   │   ├── test_cases.py   # Test case management
│   │   └── execution.py    # Code execution endpoints
│   └── services/           # Business logic
│       └── code_runner.py  # Safe code execution service
├── frontend/               # Streamlit frontend
│   ├── app.py             # Main application
│   ├── api_client.py      # Backend API client
│   └── pages/             # UI pages
│       ├── practice.py    # Code practice interface
│       ├── manage_problems.py  # Problem management
│       └── progress.py    # Analytics and tracking
├── shared/                # Shared models and utilities
│   └── models.py         # Pydantic data models
├── data/                 # SQLite database storage
├── tests/               # Test suite
└── create_sample_problems.py  # Sample data generator
```

## 🔧 Architecture

### Backend (FastAPI)
- **REST API** with automatic OpenAPI documentation
- **SQLAlchemy ORM** with SQLite database
- **Safe code execution** environment with restricted imports
- **CORS-enabled** for frontend communication

### Frontend (Streamlit)
- **Interactive web interface** with real-time updates
- **Code editor** with syntax highlighting (streamlit-ace)
- **Data visualizations** using Plotly
- **Responsive design** with multi-page navigation

### Database Schema
- **Problems**: Store problem metadata, descriptions, and function signatures
- **Test Cases**: Input/output pairs for automated testing
- **Attempts**: Track all code submission attempts with results
- **Solutions**: Save and manage personal solutions

### Security Features
- **Sandboxed code execution** with restricted built-ins
- **Import restrictions** to prevent system access
- **Execution timeouts** to prevent infinite loops
- **Error handling** with detailed stack traces

## 🎯 Usage Examples

### Creating a New Problem
1. Navigate to "Manage Problems" tab
2. Fill in problem details (title, description, difficulty)
3. Add function signature for coding problems
4. Create test cases with input/output pairs
5. Save and start practicing!

### Solving Problems
1. Go to "Practice Problems" tab
2. Filter by type, difficulty, or search
3. Select a problem to open the code editor
4. Write your solution and run tests
5. View detailed results and execution times

### Tracking Progress
1. Visit "Progress Tracking" tab
2. View overall statistics and success rates
3. Analyze performance by difficulty and problem type
4. Review attempt history and improvement trends

## 🧪 Testing

Run the test suite:
```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_code_runner.py -v

# Run with coverage
pytest tests/ --cov=backend --cov=frontend
```

## 📚 Sample Problems Included

The application comes with pre-built problems:

**LeetCode Style:**
- Two Sum (Easy)
- Valid Parentheses (Easy) 
- Longest Substring Without Repeating Characters (Medium)

**Machine Learning:**
- Linear Regression from Scratch (Medium)
- K-Means Clustering Implementation (Hard)

**System Design:**
- URL Shortener Design (Medium)
- Real-time Chat System (Hard)
- Social Media News Feed (Hard)

## 🔄 Development

### Adding New Features
1. Backend changes: Add routes in `backend/routes/`
2. Frontend changes: Update pages in `frontend/pages/`
3. Database changes: Update models in `shared/models.py` and `backend/database.py`

### Running in Development Mode
```bash
# Backend with auto-reload
cd backend
uvicorn main:app --reload

# Frontend with auto-reload (default behavior)
cd frontend
streamlit run app.py
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

## 📝 License

This project is open source and available under the MIT License.

## 🆘 Troubleshooting

**Backend won't start:**
- Check if port 8000 is available
- Verify all dependencies are installed
- Check the console for error messages

**Frontend can't connect to backend:**
- Ensure backend is running on http://localhost:8000
- Check for CORS issues in browser console
- Verify API endpoints are accessible

**Code execution fails:**
- Check for infinite loops or high memory usage
- Verify function signature matches expected format
- Review error messages for syntax issues

**Database issues:**
- Delete `data/problems.db` to reset database
- Check file permissions in data directory
- Ensure SQLite is properly installed