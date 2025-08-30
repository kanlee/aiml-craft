from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import json

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from backend.database import get_db, TestCase as DBTestCase
from shared.models import TestCase

router = APIRouter(prefix="/test-cases", tags=["test-cases"])

@router.post("/", response_model=TestCase)
def create_test_case(test_case: TestCase, db: Session = Depends(get_db)):
    db_test_case = DBTestCase(
        problem_id=test_case.problem_id,
        input_data=test_case.input_data,
        expected_output=test_case.expected_output,
        description=test_case.description
    )
    db.add(db_test_case)
    db.commit()
    db.refresh(db_test_case)
    
    return TestCase(
        id=db_test_case.id,
        problem_id=db_test_case.problem_id,
        input_data=db_test_case.input_data,
        expected_output=db_test_case.expected_output,
        description=db_test_case.description
    )

@router.get("/problem/{problem_id}", response_model=List[TestCase])
def get_test_cases_for_problem(problem_id: int, db: Session = Depends(get_db)):
    db_test_cases = db.query(DBTestCase).filter(DBTestCase.problem_id == problem_id).all()
    
    return [
        TestCase(
            id=tc.id,
            problem_id=tc.problem_id,
            input_data=tc.input_data,
            expected_output=tc.expected_output,
            description=tc.description
        ) for tc in db_test_cases
    ]

@router.delete("/{test_case_id}")
def delete_test_case(test_case_id: int, db: Session = Depends(get_db)):
    db_test_case = db.query(DBTestCase).filter(DBTestCase.id == test_case_id).first()
    if not db_test_case:
        raise HTTPException(status_code=404, detail="Test case not found")
    
    db.delete(db_test_case)
    db.commit()
    return {"message": "Test case deleted successfully"}