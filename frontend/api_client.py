import requests
from typing import List, Dict, Any, Optional
import json

API_BASE_URL = "http://localhost:8000"

class APIClient:
    def __init__(self, base_url: str = API_BASE_URL):
        self.base_url = base_url
    
    def create_problem(self, problem_data: Dict[str, Any]) -> Dict[str, Any]:
        response = requests.post(f"{self.base_url}/problems/", json=problem_data)
        response.raise_for_status()
        return response.json()
    
    def get_problems(self, problem_type: str = None, difficulty: str = None) -> List[Dict[str, Any]]:
        params = {}
        if problem_type:
            params['problem_type'] = problem_type
        if difficulty:
            params['difficulty'] = difficulty
            
        response = requests.get(f"{self.base_url}/problems/", params=params)
        response.raise_for_status()
        return response.json()
    
    def get_problem(self, problem_id: int) -> Dict[str, Any]:
        response = requests.get(f"{self.base_url}/problems/{problem_id}")
        response.raise_for_status()
        return response.json()
    
    def update_problem(self, problem_id: int, problem_data: Dict[str, Any]) -> Dict[str, Any]:
        response = requests.put(f"{self.base_url}/problems/{problem_id}", json=problem_data)
        response.raise_for_status()
        return response.json()
    
    def delete_problem(self, problem_id: int):
        response = requests.delete(f"{self.base_url}/problems/{problem_id}")
        response.raise_for_status()
        return response.json()
    
    def create_test_case(self, test_case_data: Dict[str, Any]) -> Dict[str, Any]:
        response = requests.post(f"{self.base_url}/test-cases/", json=test_case_data)
        response.raise_for_status()
        return response.json()
    
    def get_test_cases(self, problem_id: int) -> List[Dict[str, Any]]:
        response = requests.get(f"{self.base_url}/test-cases/problem/{problem_id}")
        response.raise_for_status()
        return response.json()
    
    def run_code(self, problem_id: int, code: str) -> Dict[str, Any]:
        response = requests.post(
            f"{self.base_url}/execute/run/{problem_id}",
            params={"code": code}
        )
        response.raise_for_status()
        return response.json()
    
    def get_attempts(self, problem_id: int) -> List[Dict[str, Any]]:
        response = requests.get(f"{self.base_url}/execute/attempts/{problem_id}")
        response.raise_for_status()
        return response.json()