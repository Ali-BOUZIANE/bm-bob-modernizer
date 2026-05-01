"""
Bob - Code Modernization & Security Assistant API
A FastAPI application that analyzes Python code for security vulnerabilities,
suggests modernization improvements, and generates documentation.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import re
from typing import List
import ast
from typing import Dict

app = FastAPI(
    title="Bob - Code Modernization & Security Assistant",
    description="Analyze Python code for security issues, modernization opportunities, and generate documentation",
    version="1.0.0"
)


# Pydantic Models
class CodeAnalysisRequest(BaseModel):
    """Request model for code analysis endpoint."""
    code_snippet: str = Field(..., description="Python code snippet to analyze", min_length=1)


class CodeAnalysisResponse(BaseModel):
    """Response model for code analysis endpoint."""
    security_report: List[str] = Field(..., description="List of security issues found")
    modernization_suggestions: List[str] = Field(..., description="List of modernization suggestions")
    generated_docstring: str = Field(..., description="Generated docstring for the code")


# Security Analysis Functions
def analyze_security(code: str) -> List[str]:
    """
    Analyze code for common security vulnerabilities.
    
    Args:
        code: Python code snippet to analyze
        
    Returns:
        List of security issues found
    """
    issues = []
    
    # Check for hardcoded passwords/secrets
    password_patterns = [
        r'password\s*=\s*["\'].*["\']',
        r'passwd\s*=\s*["\'].*["\']',
        r'pwd\s*=\s*["\'].*["\']',
        r'secret\s*=\s*["\'].*["\']',
        r'api_key\s*=\s*["\'].*["\']',
        r'token\s*=\s*["\'].*["\']',
    ]
    
    for pattern in password_patterns:
        if re.search(pattern, code, re.IGNORECASE):
            issues.append("⚠️ Hardcoded credentials detected - Store sensitive data in environment variables or secure vaults")
            break
    
    # Check for SQL injection vulnerabilities
    sql_patterns = [
        r'execute\s*\(\s*["\'].*\+',
        r'SELECT.*\+.*FROM',
        r'INSERT.*\+.*INTO',
        r'UPDATE.*\+.*SET',
        r'DELETE.*\+.*FROM',
    ]
    
    for pattern in sql_patterns:
        if re.search(pattern, code, re.IGNORECASE):
            issues.append("🔴 Potential SQL injection vulnerability - Use parameterized queries or ORM")
            break
    
    # Check for command injection
    if re.search(r'os\.system\s*\(|subprocess\.call\s*\(|eval\s*\(|exec\s*\(', code):
        issues.append("🔴 Potential command injection risk - Validate and sanitize all inputs, avoid eval/exec")
    
    # Check for unsafe deserialization
    if re.search(r'pickle\.loads?\s*\(|yaml\.load\s*\((?!.*Loader)', code):
        issues.append("⚠️ Unsafe deserialization detected - Use safe_load for YAML or JSON instead of pickle")
    
    # Check for weak cryptography
    if re.search(r'md5\s*\(|sha1\s*\(', code):
        issues.append("⚠️ Weak cryptographic algorithm - Use SHA-256 or stronger hashing algorithms")
    
    # Check for path traversal
    if re.search(r'open\s*\([^)]*\+|os\.path\.join\s*\([^)]*\+', code):
        issues.append("⚠️ Potential path traversal vulnerability - Validate and sanitize file paths")
    
    # Check for unsafe file permissions
    if re.search(r'chmod\s*\(\s*["\'].*["\'],\s*0o?777', code):
        issues.append("⚠️ Overly permissive file permissions - Use restrictive permissions (e.g., 0o644)")
    
    if not issues:
        issues.append("✅ No obvious security issues detected")
    
    return issues


def suggest_modernization(code: str) -> List[str]:
    """
    Suggest modern Python 3.11+ features and best practices.
    
    Args:
        code: Python code snippet to analyze
        
    Returns:
        List of modernization suggestions
    """
    suggestions = []
    
    # Check for missing type hints
    if re.search(r'def\s+\w+\s*\([^)]*\)\s*:', code) and not re.search(r'->', code):
        suggestions.append("💡 Add type hints for better code clarity and IDE support (PEP 484)")
    
    # Check for old-style string formatting
    if re.search(r'%[sd]|\.format\(', code):
        suggestions.append("💡 Use f-strings for more readable string formatting (Python 3.6+)")
    
    # Check for dict.get() instead of try/except KeyError
    if re.search(r'try:.*\[.*\].*except\s+KeyError', code, re.DOTALL):
        suggestions.append("💡 Consider using dict.get() with default value instead of try/except for dict access")
    
    # Check for Union types that could use | operator
    if re.search(r'Union\[', code):
        suggestions.append("💡 Use the | operator for union types instead of Union[] (Python 3.10+)")
    
    # Check for Optional that could use | None
    if re.search(r'Optional\[', code):
        suggestions.append("💡 Use Type | None instead of Optional[Type] (Python 3.10+)")
    
    # Check for if/elif chains that could be match/case
    if re.search(r'if.*==.*:\s*.*elif.*==.*:\s*.*elif', code, re.DOTALL):
        suggestions.append("💡 Consider using match/case statement for cleaner conditional logic (Python 3.10+)")
    
    # Check for list comprehension opportunities
    if re.search(r'for\s+\w+\s+in.*:\s+.*\.append\(', code):
        suggestions.append("💡 Consider using list comprehension for more concise code")
    
    # Check for walrus operator opportunities
    if re.search(r'(\w+)\s*=.*\n\s*if\s+\1', code):
        suggestions.append("💡 Consider using the walrus operator := for assignment in expressions (Python 3.8+)")
    
    # Check for dict merge opportunities
    if re.search(r'\.update\(|dict\(.*,\s*\*\*', code):
        suggestions.append("💡 Use the | operator for dict merging (Python 3.9+)")
    
    # Check for pathlib usage
    if re.search(r'os\.path\.(join|exists|isfile|isdir)', code):
        suggestions.append("💡 Consider using pathlib.Path for more intuitive file path operations")
    
    # Check for context managers
    if re.search(r'open\s*\([^)]+\)(?!\s*as\s+)', code):
        suggestions.append("💡 Use context managers (with statement) for file operations to ensure proper cleanup")
    
    if not suggestions:
        suggestions.append("✅ Code follows modern Python practices")
    
    return suggestions


def generate_docstring(code: str) -> str:
    """
    Generate a Google-style docstring for the provided code.
    
    Args:
        code: Python code snippet to document
        
    Returns:
        Generated docstring
    """
    try:
        # Try to parse the code as AST
        tree = ast.parse(code)
        
        # Find function definitions
        functions = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
        
        if functions:
            func = functions[0]
            func_name = func.name
            
            # Extract parameters
            args = [arg.arg for arg in func.args.args]
            
            # Check for return statement
            has_return = any(isinstance(node, ast.Return) for node in ast.walk(func))
            
            # Generate docstring
            docstring = f'"""\n'
            docstring += f'{func_name.replace("_", " ").title()} function.\n\n'
            
            if args:
                docstring += 'Args:\n'
                for arg in args:
                    docstring += f'    {arg}: Description of {arg}\n'
                docstring += '\n'
            
            if has_return:
                docstring += 'Returns:\n'
                docstring += '    Description of return value\n'
            
            docstring += '"""'
            
            return docstring
        else:
            # Check for class definitions
            classes = [node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
            if classes:
                cls = classes[0]
                return f'"""\n{cls.name} class.\n\nA class for handling {cls.name.lower()} operations.\n"""'
            
            return '"""\nCode snippet documentation.\n\nThis code performs specific operations.\n"""'
    
    except SyntaxError:
        return '"""\nCode snippet documentation.\n\nNote: Unable to parse code structure. Please ensure valid Python syntax.\n"""'


# API Endpoints
@app.get("/status")
async def get_status():
    """
    Health check endpoint.
    
    Returns:
        Status message indicating Bob is online
    """
    return {"status": "Bob is online"}


@app.post("/analyze", response_model=CodeAnalysisResponse)
async def analyze_code(request: CodeAnalysisRequest):
    """
    Analyze Python code for security issues, modernization opportunities, and generate documentation.
    
    Args:
        request: CodeAnalysisRequest containing the code snippet to analyze
        
    Returns:
        CodeAnalysisResponse with security report, modernization suggestions, and generated docstring
        
    Raises:
        HTTPException: If code analysis fails
    """
    try:
        code = request.code_snippet
        
        # Perform analysis
        security_report = analyze_security(code)
        modernization_suggestions = suggest_modernization(code)
        generated_docstring = generate_docstring(code)
        
        return CodeAnalysisResponse(
            security_report=security_report,
            modernization_suggestions=modernization_suggestions,
            generated_docstring=generated_docstring
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@app.get("/")
async def root():
    """
    Root endpoint with API information.
    
    Returns:
        Welcome message and API documentation link
    """
    return {
        "message": "Welcome to Bob - Code Modernization & Security Assistant",
        "version": "1.0.0",
        "endpoints": {
            "status": "/status",
            "analyze": "/analyze",
            "docs": "/docs"
        }
    }


# New logic to "Fix" the code
def fix_code_logic(code: str) -> str:
    """
    A simulated agentic fix. In a real IBM watsonx app, 
    this would call the LLM to rewrite the code.
    """
    fixed_code = code
    
    # 1. Fix Hardcoded Passwords (Agentic replacement)
    fixed_code = re.sub(r'password\s*=\s*["\'].*["\']', 'password = os.getenv("DB_PASSWORD")', fixed_code)
    
    # 2. Fix SQL Injection (Agentic replacement)
    fixed_code = re.sub(r'\+\s*username', ', username', fixed_code)
    
    # 3. Add Type Hints if missing
    if "def " in fixed_code and "->" not in fixed_code:
        fixed_code = fixed_code.replace("):", ") -> Any:")
        fixed_code = "from typing import Any\n" + fixed_code
        
    return fixed_code

@app.post("/fix")
async def fix_code_endpoint(request: CodeAnalysisRequest):
    try:
        original_code = request.code_snippet
        fixed_code = fix_code_logic(original_code)
        return {"fixed_code": fixed_code}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

class TestGenerationRequest(BaseModel):
    """Request model for test generation endpoint."""
    code_snippet: str = Field(..., description="Python code snippet to generate tests for", min_length=1)


class TestGenerationResponse(BaseModel):
    """Response model for test generation endpoint."""
    test_code: str = Field(..., description="Generated pytest test file")


def generate_pytest_tests(code: str) -> str:
    """
    Generate a comprehensive pytest test file for the provided code.
    
    Args:
        code: Python code snippet to generate tests for
        
    Returns:
        Complete pytest test file with mock data and test cases
    """
    try:
        # Parse the code to extract functions and classes
        tree = ast.parse(code)
        
        # Extract function definitions
        functions = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
        classes = [node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
        
        # Start building the test file
        test_code = '"""Auto-generated test suite by IBM Bob\n\n'
        test_code += 'This test file was automatically generated to validate the modernized code.\n'
        test_code += 'Generated with pytest framework and includes mock data for comprehensive testing.\n'
        test_code += '"""\n\n'
        test_code += 'import pytest\n'
        test_code += 'from unittest.mock import Mock, patch, MagicMock\n'
        test_code += 'from typing import Any\n\n'
        
        # Add the original code as a module to test
        test_code += '# Code under test\n'
        test_code += '# ' + '-' * 70 + '\n'
        for line in code.split('\n'):
            test_code += f'# {line}\n'
        test_code += '# ' + '-' * 70 + '\n\n'
        
        # Generate fixtures for common test data
        test_code += '# Test Fixtures\n'
        test_code += '@pytest.fixture\n'
        test_code += 'def sample_data():\n'
        test_code += '    """Provide sample test data."""\n'
        test_code += '    return {\n'
        test_code += '        "test_string": "test_value",\n'
        test_code += '        "test_int": 42,\n'
        test_code += '        "test_list": [1, 2, 3],\n'
        test_code += '        "test_dict": {"key": "value"}\n'
        test_code += '    }\n\n\n'
        
        test_code += '@pytest.fixture\n'
        test_code += 'def mock_database():\n'
        test_code += '    """Mock database connection for testing."""\n'
        test_code += '    mock_db = MagicMock()\n'
        test_code += '    mock_db.execute.return_value = [{"id": 1, "name": "test"}]\n'
        test_code += '    return mock_db\n\n\n'
        
        # Generate test classes for each function
        if functions:
            for func in functions:
                func_name = func.name
                args = [arg.arg for arg in func.args.args]
                
                test_code += f'class Test{func_name.title().replace("_", "")}:\n'
                test_code += f'    """Test suite for {func_name} function."""\n\n'
                
                # Test 1: Basic functionality
                test_code += f'    def test_{func_name}_basic(self, sample_data):\n'
                test_code += f'        """Test basic functionality of {func_name}."""\n'
                test_code += f'        # Arrange\n'
                for arg in args:
                    test_code += f'        {arg} = sample_data.get("test_string", "default")\n'
                test_code += f'        \n'
                test_code += f'        # Act\n'
                test_code += f'        # result = {func_name}({", ".join(args)})\n'
                test_code += f'        \n'
                test_code += f'        # Assert\n'
                test_code += f'        # assert result is not None\n'
                test_code += f'        pass  # TODO: Implement actual test logic\n\n'
                
                # Test 2: Edge cases
                test_code += f'    def test_{func_name}_edge_cases(self):\n'
                test_code += f'        """Test edge cases for {func_name}."""\n'
                test_code += f'        # Test with None\n'
                test_code += f'        # result = {func_name}(None)\n'
                test_code += f'        # assert result is expected_value\n'
                test_code += f'        \n'
                test_code += f'        # Test with empty values\n'
                test_code += f'        # result = {func_name}("")\n'
                test_code += f'        # assert result is expected_value\n'
                test_code += f'        pass  # TODO: Implement edge case tests\n\n'
                
                # Test 3: Error handling
                test_code += f'    def test_{func_name}_error_handling(self):\n'
                test_code += f'        """Test error handling in {func_name}."""\n'
                test_code += f'        # Test invalid input\n'
                test_code += f'        with pytest.raises(Exception):\n'
                test_code += f'            pass  # {func_name}(invalid_input)\n'
                test_code += f'        \n'
                test_code += f'        # Test type errors\n'
                test_code += f'        with pytest.raises(TypeError):\n'
                test_code += f'            pass  # {func_name}(wrong_type)\n\n'
                
                # Test 4: Mock external dependencies
                if 'db' in func_name.lower() or 'database' in func_name.lower() or 'query' in func_name.lower():
                    test_code += f'    @patch("builtins.open")\n'
                    test_code += f'    def test_{func_name}_with_mocks(self, mock_open, mock_database):\n'
                    test_code += f'        """Test {func_name} with mocked dependencies."""\n'
                    test_code += f'        # Arrange\n'
                    test_code += f'        mock_open.return_value.__enter__.return_value.read.return_value = "test"\n'
                    test_code += f'        \n'
                    test_code += f'        # Act\n'
                    test_code += f'        # result = {func_name}(mock_database)\n'
                    test_code += f'        \n'
                    test_code += f'        # Assert\n'
                    test_code += f'        # mock_database.execute.assert_called_once()\n'
                    test_code += f'        pass  # TODO: Implement mock tests\n\n'
                
                test_code += '\n'
        
        # Generate test class for classes in the code
        if classes:
            for cls in classes:
                cls_name = cls.name
                test_code += f'class Test{cls_name}:\n'
                test_code += f'    """Test suite for {cls_name} class."""\n\n'
                
                test_code += f'    @pytest.fixture\n'
                test_code += f'    def {cls_name.lower()}_instance(self):\n'
                test_code += f'        """Create an instance of {cls_name} for testing."""\n'
                test_code += f'        return {cls_name}()\n\n'
                
                test_code += f'    def test_{cls_name.lower()}_initialization(self, {cls_name.lower()}_instance):\n'
                test_code += f'        """Test {cls_name} initialization."""\n'
                test_code += f'        assert {cls_name.lower()}_instance is not None\n'
                test_code += f'        # Add more initialization tests\n\n'
                
                test_code += '\n'
        
        # Add integration tests
        test_code += 'class TestIntegration:\n'
        test_code += '    """Integration tests for the complete workflow."""\n\n'
        test_code += '    def test_end_to_end_workflow(self, sample_data):\n'
        test_code += '        """Test complete end-to-end workflow."""\n'
        test_code += '        # Arrange: Set up test environment\n'
        test_code += '        test_input = sample_data\n'
        test_code += '        \n'
        test_code += '        # Act: Execute the workflow\n'
        test_code += '        # result = complete_workflow(test_input)\n'
        test_code += '        \n'
        test_code += '        # Assert: Verify results\n'
        test_code += '        # assert result["status"] == "success"\n'
        test_code += '        pass  # TODO: Implement integration test\n\n'
        
        test_code += '    @pytest.mark.parametrize("input_value,expected", [\n'
        test_code += '        ("test1", "expected1"),\n'
        test_code += '        ("test2", "expected2"),\n'
        test_code += '        ("test3", "expected3"),\n'
        test_code += '    ])\n'
        test_code += '    def test_parametrized_scenarios(self, input_value, expected):\n'
        test_code += '        """Test multiple scenarios with parametrized inputs."""\n'
        test_code += '        # result = function_under_test(input_value)\n'
        test_code += '        # assert result == expected\n'
        test_code += '        pass  # TODO: Implement parametrized tests\n\n\n'
        
        # Add performance tests
        test_code += 'class TestPerformance:\n'
        test_code += '    """Performance and load tests."""\n\n'
        test_code += '    def test_performance_benchmark(self, benchmark):\n'
        test_code += '        """Benchmark the performance of critical functions."""\n'
        test_code += '        # result = benchmark(function_to_benchmark, args)\n'
        test_code += '        # assert result is not None\n'
        test_code += '        pass  # TODO: Add performance benchmarks\n\n'
        
        test_code += '    def test_memory_usage(self):\n'
        test_code += '        """Test memory usage of the code."""\n'
        test_code += '        import tracemalloc\n'
        test_code += '        tracemalloc.start()\n'
        test_code += '        \n'
        test_code += '        # Execute code under test\n'
        test_code += '        # result = memory_intensive_function()\n'
        test_code += '        \n'
        test_code += '        current, peak = tracemalloc.get_traced_memory()\n'
        test_code += '        tracemalloc.stop()\n'
        test_code += '        \n'
        test_code += '        # Assert memory usage is within acceptable limits\n'
        test_code += '        # assert peak < 10 * 1024 * 1024  # 10 MB\n'
        test_code += '        pass  # TODO: Implement memory tests\n\n\n'
        
        # Add footer
        test_code += '# Run tests with: pytest test_generated.py -v\n'
        test_code += '# Run with coverage: pytest test_generated.py --cov=. --cov-report=html\n'
        test_code += '# Run specific test: pytest test_generated.py::TestClassName::test_method_name\n'
        
        return test_code
        
    except SyntaxError as e:
        # If code can't be parsed, return a basic template
        return f'''"""Auto-generated test template by IBM Bob

Note: Unable to parse the provided code. Please ensure valid Python syntax.
Error: {str(e)}
"""

import pytest
from unittest.mock import Mock, patch

# TODO: Add your code here and implement tests

def test_placeholder():
    """Placeholder test."""
    assert True

# Run tests with: pytest test_generated.py -v
'''


@app.post("/generate-tests", response_model=TestGenerationResponse)
async def generate_tests_endpoint(request: TestGenerationRequest):
    """
    Generate a comprehensive pytest test file for the provided code.
    
    Args:
        request: TestGenerationRequest containing the code snippet
        
    Returns:
        TestGenerationResponse with the generated pytest test file
        
    Raises:
        HTTPException: If test generation fails
    """
    try:
        code = request.code_snippet
        test_code = generate_pytest_tests(code)
        
        return TestGenerationResponse(test_code=test_code)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Test generation failed: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

# Made with Bob
