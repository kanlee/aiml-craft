from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Dict, Any
import json

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from backend.database import get_db, Attempt as DBAttempt, TestCase as DBTestCase
from backend.services.code_runner import run_test_cases
from shared.models import Attempt

router = APIRouter(prefix="/execute", tags=["execution"])

@router.post("/run/{problem_id}")
def run_code(problem_id: int, code: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    # Get test cases for the problem
    test_cases = db.query(DBTestCase).filter(DBTestCase.problem_id == problem_id).all()
    
    if not test_cases:
        raise HTTPException(status_code=404, detail="No test cases found for this problem")
    
    # Convert to list of dicts for code runner
    test_case_data = [
        {
            'input_data': tc.input_data,
            'expected_output': tc.expected_output,
            'description': tc.description
        } for tc in test_cases
    ]
    
    # Run the code against test cases
    results = run_test_cases(code, test_case_data)
    
    # Save attempt to database
    db_attempt = DBAttempt(
        problem_id=problem_id,
        code=code,
        passed=results['overall_passed'],
        execution_time=sum(detail['execution_time'] for detail in results['details']),
        error_message=None if results['overall_passed'] else "Some test cases failed"
    )
    db.add(db_attempt)
    db.commit()
    
    return {
        "attempt_id": db_attempt.id,
        "results": results
    }

@router.get("/attempts/{problem_id}", response_model=List[Attempt])
def get_attempts(problem_id: int, db: Session = Depends(get_db)):
    db_attempts = db.query(DBAttempt).filter(
        DBAttempt.problem_id == problem_id
    ).order_by(DBAttempt.created_at.desc()).all()
    
    return [
        Attempt(
            id=a.id,
            problem_id=a.problem_id,
            code=a.code,
            passed=a.passed,
            execution_time=a.execution_time,
            error_message=a.error_message,
            created_at=a.created_at
        ) for a in db_attempts
    ]