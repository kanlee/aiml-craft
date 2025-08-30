import pytest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.services.code_runner import safe_execute_code, run_test_cases

def test_safe_execute_code_simple():
    """Test basic code execution"""
    code = """
def add(a, b):
    return a + b
"""
    test_input = '[1, 2]'
    
    success, output, exec_time, error = safe_execute_code(code, test_input)
    
    assert success == True
    assert output.strip() == "3"
    assert exec_time > 0
    assert error == ""

def test_safe_execute_code_with_error():
    """Test code execution with error"""
    code = """
def divide(a, b):
    return a / b
"""
    test_input = '[1, 0]'
    
    success, output, exec_time, error = safe_execute_code(code, test_input)
    
    assert success == False
    assert "ZeroDivisionError" in error
    assert exec_time > 0

def test_run_test_cases():
    """Test running multiple test cases"""
    code = """
def twoSum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []
"""
    
    test_cases = [
        {
            'input_data': '[[2, 7, 11, 15], 9]',
            'expected_output': '[0, 1]',
            'description': 'Basic test'
        },
        {
            'input_data': '[[3, 2, 4], 6]',
            'expected_output': '[1, 2]',
            'description': 'Different indices'
        }
    ]
    
    results = run_test_cases(code, test_cases)
    
    assert results['total'] == 2
    assert results['passed'] == 2
    assert results['overall_passed'] == True
    assert len(results['details']) == 2

def test_run_test_cases_with_failures():
    """Test running test cases with some failures"""
    code = """
def add(a, b):
    return a + b + 1  # Intentionally wrong
"""
    
    test_cases = [
        {
            'input_data': '[1, 2]',
            'expected_output': '3',
            'description': 'Should fail'
        }
    ]
    
    results = run_test_cases(code, test_cases)
    
    assert results['total'] == 1
    assert results['passed'] == 0
    assert results['overall_passed'] == False

if __name__ == "__main__":
    pytest.main([__file__])