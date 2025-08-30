import json
import sys
import io
import time
import traceback
from typing import Dict, Any, Tuple

def safe_execute_code(code: str, test_input: str) -> Tuple[bool, str, float, str]:
    """
    Safely execute Python code with given input and return results.
    
    Args:
        code: The Python code to execute
        test_input: JSON string of input parameters
        
    Returns:
        Tuple of (success, output, execution_time, error_message)
    """
    
    # Redirect stdout to capture prints
    old_stdout = sys.stdout
    sys.stdout = captured_output = io.StringIO()
    
    start_time = time.time()
    
    try:
        # Parse test input
        inputs = json.loads(test_input)
        
        # Create a safe execution environment
        exec_globals = {
            '__builtins__': {
                'len': len, 'range': range, 'enumerate': enumerate,
                'zip': zip, 'map': map, 'filter': filter, 'sum': sum,
                'max': max, 'min': min, 'abs': abs, 'round': round,
                'sorted': sorted, 'reversed': reversed, 'any': any, 'all': all,
                'int': int, 'float': float, 'str': str, 'bool': bool,
                'list': list, 'dict': dict, 'set': set, 'tuple': tuple,
                'print': print, 'type': type, 'isinstance': isinstance,
                'hasattr': hasattr, 'getattr': getattr, 'setattr': setattr,
            },
            'json': json,
            'math': __import__('math'),
            'collections': __import__('collections'),
            'itertools': __import__('itertools'),
            'heapq': __import__('heapq'),
            'bisect': __import__('bisect'),
            'functools': __import__('functools'),
            're': __import__('re'),
        }
        
        # For ML problems, add common libraries
        try:
            exec_globals['numpy'] = __import__('numpy')
            exec_globals['np'] = exec_globals['numpy']
        except ImportError:
            pass
            
        try:
            exec_globals['pandas'] = __import__('pandas') 
            exec_globals['pd'] = exec_globals['pandas']
        except ImportError:
            pass
        
        exec_locals = {}
        
        # Execute the code
        exec(code, exec_globals, exec_locals)
        
        # Find the solution function (assume it's the first function defined)
        solution_func = None
        for name, obj in exec_locals.items():
            if callable(obj) and not name.startswith('_'):
                solution_func = obj
                break
        
        if solution_func is None:
            return False, "", 0, "No callable function found in code"
        
        # Call the function with inputs
        if isinstance(inputs, list):
            result = solution_func(*inputs)
        else:
            result = solution_func(inputs)
        
        execution_time = time.time() - start_time
        
        # Get any printed output
        printed_output = captured_output.getvalue()
        output = printed_output if printed_output else str(result)
        
        return True, output, execution_time, ""
        
    except Exception as e:
        execution_time = time.time() - start_time
        error_msg = f"{type(e).__name__}: {str(e)}\n{traceback.format_exc()}"
        return False, "", execution_time, error_msg
        
    finally:
        sys.stdout = old_stdout

def run_test_cases(code: str, test_cases: list) -> Dict[str, Any]:
    """
    Run code against multiple test cases.
    
    Args:
        code: The Python code to test
        test_cases: List of test case dictionaries
        
    Returns:
        Dictionary with test results
    """
    results = {
        'passed': 0,
        'total': len(test_cases),
        'details': [],
        'overall_passed': False
    }
    
    for i, test_case in enumerate(test_cases):
        success, output, exec_time, error = safe_execute_code(
            code, test_case['input_data']
        )
        
        expected = test_case['expected_output']
        passed = success and str(output).strip() == str(expected).strip()
        
        if passed:
            results['passed'] += 1
            
        results['details'].append({
            'test_case': i + 1,
            'passed': passed,
            'input': test_case['input_data'],
            'expected': expected,
            'actual': output if success else error,
            'execution_time': exec_time,
            'error': error if not success else None
        })
    
    results['overall_passed'] = results['passed'] == results['total']
    return results