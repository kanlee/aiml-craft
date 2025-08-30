from enum import Enum
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime

class ProblemType(str, Enum):
    LEETCODE = "leetcode"
    ML = "ml"
    SYSTEM_DESIGN = "system_design"

class Difficulty(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"

class Problem(BaseModel):
    id: Optional[int] = None
    title: str
    description: str
    problem_type: ProblemType
    difficulty: Difficulty
    tags: List[str] = []
    function_signature: Optional[str] = None  # For coding problems
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

class TestCase(BaseModel):
    id: Optional[int] = None
    problem_id: int
    input_data: str  # JSON string
    expected_output: str  # JSON string
    description: Optional[str] = None

class Attempt(BaseModel):
    id: Optional[int] = None
    problem_id: int
    code: str
    passed: bool
    execution_time: Optional[float] = None
    error_message: Optional[str] = None
    created_at: Optional[datetime] = None

class Solution(BaseModel):
    id: Optional[int] = None
    problem_id: int
    code: str
    notes: Optional[str] = None
    is_optimal: bool = False
    created_at: Optional[datetime] = None