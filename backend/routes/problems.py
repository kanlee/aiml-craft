from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import json

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from backend.database import get_db, Problem as DBProblem, TestCase as DBTestCase
from shared.models import Problem, TestCase, ProblemType, Difficulty

router = APIRouter(prefix="/problems", tags=["problems"])

@router.post("/", response_model=Problem)
def create_problem(problem: Problem, db: Session = Depends(get_db)):
    db_problem = DBProblem(
        title=problem.title,
        description=problem.description,
        problem_type=problem.problem_type,
        difficulty=problem.difficulty,
        tags=json.dumps(problem.tags),
        function_signature=problem.function_signature
    )
    db.add(db_problem)
    db.commit()
    db.refresh(db_problem)
    
    # Convert back to Pydantic model
    return Problem(
        id=db_problem.id,
        title=db_problem.title,
        description=db_problem.description,
        problem_type=db_problem.problem_type,
        difficulty=db_problem.difficulty,
        tags=json.loads(db_problem.tags) if db_problem.tags else [],
        function_signature=db_problem.function_signature,
        created_at=db_problem.created_at,
        updated_at=db_problem.updated_at
    )

@router.get("/", response_model=List[Problem])
def list_problems(
    problem_type: ProblemType = None,
    difficulty: Difficulty = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    query = db.query(DBProblem)
    
    if problem_type:
        query = query.filter(DBProblem.problem_type == problem_type)
    if difficulty:
        query = query.filter(DBProblem.difficulty == difficulty)
    
    db_problems = query.offset(skip).limit(limit).all()
    
    return [
        Problem(
            id=p.id,
            title=p.title,
            description=p.description,
            problem_type=p.problem_type,
            difficulty=p.difficulty,
            tags=json.loads(p.tags) if p.tags else [],
            function_signature=p.function_signature,
            created_at=p.created_at,
            updated_at=p.updated_at
        ) for p in db_problems
    ]

@router.get("/{problem_id}", response_model=Problem)
def get_problem(problem_id: int, db: Session = Depends(get_db)):
    db_problem = db.query(DBProblem).filter(DBProblem.id == problem_id).first()
    if not db_problem:
        raise HTTPException(status_code=404, detail="Problem not found")
    
    return Problem(
        id=db_problem.id,
        title=db_problem.title,
        description=db_problem.description,
        problem_type=db_problem.problem_type,
        difficulty=db_problem.difficulty,
        tags=json.loads(db_problem.tags) if db_problem.tags else [],
        function_signature=db_problem.function_signature,
        created_at=db_problem.created_at,
        updated_at=db_problem.updated_at
    )

@router.put("/{problem_id}", response_model=Problem)
def update_problem(problem_id: int, problem: Problem, db: Session = Depends(get_db)):
    db_problem = db.query(DBProblem).filter(DBProblem.id == problem_id).first()
    if not db_problem:
        raise HTTPException(status_code=404, detail="Problem not found")
    
    db_problem.title = problem.title
    db_problem.description = problem.description
    db_problem.problem_type = problem.problem_type
    db_problem.difficulty = problem.difficulty
    db_problem.tags = json.dumps(problem.tags)
    db_problem.function_signature = problem.function_signature
    
    db.commit()
    db.refresh(db_problem)
    
    return Problem(
        id=db_problem.id,
        title=db_problem.title,
        description=db_problem.description,
        problem_type=db_problem.problem_type,
        difficulty=db_problem.difficulty,
        tags=json.loads(db_problem.tags) if db_problem.tags else [],
        function_signature=db_problem.function_signature,
        created_at=db_problem.created_at,
        updated_at=db_problem.updated_at
    )

@router.delete("/{problem_id}")
def delete_problem(problem_id: int, db: Session = Depends(get_db)):
    db_problem = db.query(DBProblem).filter(DBProblem.id == problem_id).first()
    if not db_problem:
        raise HTTPException(status_code=404, detail="Problem not found")
    
    db.delete(db_problem)
    db.commit()
    return {"message": "Problem deleted successfully"}