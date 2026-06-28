from __future__ import annotations
import json
import os
import traceback
from datetime import date, datetime
from pathlib import Path

from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, HTTPException, Depends, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import func
from sqlalchemy.orm import Session

from .database import init_db, get_db, StoredProblem, Card, Attempt, BugReport, User
from .models import (
    Problem, ProblemType, Difficulty,
    AnswerRequest, AnswerResponse, BugReportRequest, GradeExplanationRequest,
)
from .problems import get_problem, GENERATORS
from .grading import answers_equal
from .spaced_repetition import sm2_update

app = FastAPI(title="Math Training Tool", version="0.1.0")

ERROR_QUEUE_PATH = Path(__file__).parent.parent / "error_queue.jsonl"


def _write_error(entry: dict) -> None:
    try:
        with open(ERROR_QUEUE_PATH, "a") as f:
            f.write(json.dumps(entry) + "\n")
    except Exception:
        pass


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    _write_error({
        "type": "unhandled_exception",
        "method": request.method,
        "path": str(request.url.path),
        "query": str(request.url.query),
        "status_code": 500,
        "detail": str(exc),
        "traceback": traceback.format_exc()[-800:],
        "created_at": datetime.utcnow().isoformat(),
    })
    return JSONResponse(status_code=500, content={"detail": str(exc)})


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

FRONTEND_DIR = Path(__file__).parent.parent / "frontend"


@app.on_event("startup")
def startup() -> None:
    init_db()


# ── Frontend static files ─────────────────────────────────────────────────────

app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")


@app.get("/", include_in_schema=False)
def root():
    return FileResponse(str(FRONTEND_DIR / "practice.html"))


@app.get("/practice", include_in_schema=False)
def practice_page():
    return FileResponse(str(FRONTEND_DIR / "practice.html"))


# ── Problem generation ────────────────────────────────────────────────────────

@app.get("/problem/{topic_id}", response_model=Problem)
def generate_problem(
    topic_id: str,
    type: str = Query("fill_blank", alias="type"),
    difficulty: str = Query("easy"),
    db: Session = Depends(get_db),
):
    try:
        ptype = ProblemType(type)
    except ValueError:
        raise HTTPException(400, f"Unknown problem type: {type!r}")
    try:
        diff = Difficulty(difficulty)
    except ValueError:
        raise HTTPException(400, f"Unknown difficulty: {difficulty!r}")
    if topic_id not in GENERATORS:
        raise HTTPException(404, f"Unknown topic: {topic_id!r}")

    try:
        problem = get_problem(topic_id, ptype, diff)
    except NotImplementedError as e:
        raise HTTPException(501, str(e))

    # Persist generated problem so /answer can look it up
    stored = StoredProblem(
        id=problem.id,
        topic_id=problem.topic_id,
        problem_type=problem.problem_type.value,
        difficulty=problem.difficulty.value,
        problem_json=problem.model_dump_json(),
    )
    db.merge(stored)
    db.commit()

    return problem


@app.get("/topics")
def list_topics():
    return {
        "topics": [
            {"id": "P1", "name": "Arithmetic & Fractions", "track": "prerequisites"},
            {"id": "P2", "name": "Algebra I", "track": "prerequisites"},
            {"id": "P3", "name": "Algebra II", "track": "prerequisites"},
            {"id": "P4", "name": "Trigonometry", "track": "prerequisites"},
            {"id": "P5", "name": "Pre-Calculus", "track": "prerequisites"},
            {"id": "C1", "name": "Limits", "track": "calculus"},
            {"id": "C2", "name": "Derivatives", "track": "calculus"},
            {"id": "C3", "name": "Applications", "track": "calculus"},
            {"id": "C4", "name": "Integrals", "track": "calculus"},
            {"id": "C5", "name": "Fundamental Theorem", "track": "calculus"},
            {"id": "L1", "name": "Vectors", "track": "linear_algebra"},
            {"id": "L2", "name": "Systems", "track": "linear_algebra"},
            {"id": "L3", "name": "Matrices", "track": "linear_algebra"},
            {"id": "L4", "name": "Determinants", "track": "linear_algebra"},
            {"id": "L5", "name": "Eigenvalues", "track": "linear_algebra"},
        ],
        "implemented": list(GENERATORS.keys()),
    }


# ── Answer submission ─────────────────────────────────────────────────────────

@app.post("/answer", response_model=AnswerResponse)
def submit_answer(req: AnswerRequest, db: Session = Depends(get_db)):
    stored = db.get(StoredProblem, req.problem_id)
    if not stored:
        raise HTTPException(404, f"Problem {req.problem_id!r} not found")

    problem = Problem.model_validate_json(stored.problem_json)

    if problem.problem_type == ProblemType.explain_it_back:
        raise HTTPException(400, "Explain-it-back answers use POST /explain (Phase 4)")

    correct = answers_equal(req.answer, problem.correct_answer or "")

    # Auto-compute quality if not sent by client
    if req.quality is not None:
        quality = max(0, min(5, req.quality))
    else:
        quality = 4 if correct else 1

    # Ensure default user exists
    user = db.get(User, req.user_id)
    if not user:
        user = User(id=req.user_id, username=f"user_{req.user_id}")
        db.add(user)
        db.flush()

    # Upsert card
    card = db.get(Card, req.problem_id)
    if not card:
        card = Card(
            id=req.problem_id,
            user_id=req.user_id,
            problem_id=req.problem_id,
        )
        db.add(card)
        db.flush()

    sm2_update(card, quality)

    # Record attempt
    attempt = Attempt(
        user_id=req.user_id,
        card_id=req.problem_id,
        quality=quality,
        time_taken_ms=req.time_taken_ms,
        answer_given=req.answer,
        was_correct=correct,
    )
    db.add(attempt)
    db.commit()

    return AnswerResponse(
        correct=correct,
        correct_answer=problem.correct_answer,
        worked_example=problem.worked_example,
        quality=quality,
        new_interval=card.interval,
        new_ease_factor=card.ease_factor,
        next_review=card.next_review.isoformat(),
    )


# ── Explain-it-back grading ───────────────────────────────────────────────────

@app.post("/grade_explanation")
async def grade_explanation(req: GradeExplanationRequest, db: Session = Depends(get_db)):
    import anthropic
    import json as json_mod

    stored = db.get(StoredProblem, req.problem_id)
    if not stored:
        raise HTTPException(404, f"Problem {req.problem_id!r} not found")

    problem = Problem.model_validate_json(stored.problem_json)
    if problem.problem_type != ProblemType.explain_it_back:
        raise HTTPException(400, "Not an explain-it-back problem")

    rubric_text = "\n".join(f"- {item}" for item in (problem.rubric or []))

    try:
        client = anthropic.Anthropic()
        msg = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=400,
            messages=[{
                "role": "user",
                "content": (
                    "Grade this student's math explanation for an educational tool.\n\n"
                    f"Question: {problem.question}\n\n"
                    f"Rubric (criteria to cover):\n{rubric_text}\n\n"
                    f"Student's explanation:\n{req.explanation}\n\n"
                    "Respond with JSON only (no markdown fences):\n"
                    '{"quality": <0-5>, "feedback": "<1-2 sentences>", '
                    '"covered": [<rubric items adequately addressed>]}'
                ),
            }],
        )
        result = json_mod.loads(msg.content[0].text.strip())
    except anthropic.AuthenticationError:
        _write_error({
            "type": "claude_api_auth_error",
            "path": "/grade_explanation",
            "detail": "ANTHROPIC_API_KEY missing or invalid — EIB grading unavailable",
            "created_at": datetime.utcnow().isoformat(),
        })
        raise HTTPException(503, "AI grading unavailable: check ANTHROPIC_API_KEY")
    except anthropic.APIError as e:
        _write_error({
            "type": "claude_api_error",
            "path": "/grade_explanation",
            "status_code": getattr(e, "status_code", None),
            "detail": str(e),
            "created_at": datetime.utcnow().isoformat(),
        })
        raise HTTPException(503, f"AI grading temporarily unavailable: {e}")
    except (json_mod.JSONDecodeError, Exception):
        result = {"quality": 2, "feedback": "Your explanation was received.", "covered": []}

    quality = max(0, min(5, int(result.get("quality", 2))))

    user = db.get(User, req.user_id)
    if not user:
        user = User(id=req.user_id, username=f"user_{req.user_id}")
        db.add(user)
        db.flush()

    card = db.get(Card, req.problem_id)
    if not card:
        card = Card(id=req.problem_id, user_id=req.user_id, problem_id=req.problem_id)
        db.add(card)
        db.flush()

    sm2_update(card, quality)

    attempt = Attempt(
        user_id=req.user_id,
        card_id=req.problem_id,
        quality=quality,
        time_taken_ms=req.time_taken_ms,
        answer_given=req.explanation[:500],
        was_correct=quality >= 3,
    )
    db.add(attempt)
    db.commit()

    return {
        "quality": quality,
        "feedback": result.get("feedback", ""),
        "covered": result.get("covered", []),
        "rubric": problem.rubric or [],
        "new_interval": card.interval,
        "new_ease_factor": card.ease_factor,
        "next_review": card.next_review.isoformat(),
    }


# ── Bug reporting ─────────────────────────────────────────────────────────────

BUG_QUEUE_PATH = Path(__file__).parent.parent / "bug_queue.jsonl"

@app.post("/report_bug", status_code=201)
def report_bug(req: BugReportRequest, db: Session = Depends(get_db)):
    report = BugReport(**req.model_dump())
    db.add(report)
    db.commit()
    db.refresh(report)
    # Append to bug_queue.jsonl so the file watcher can notify Claude Code
    entry = {
        "report_id": report.id,
        "topic_id": report.topic_id,
        "problem_type": report.problem_type,
        "difficulty": report.difficulty,
        "problem_id": report.problem_id,
        "correct_answer": report.correct_answer,
        "user_answer": report.user_answer,
        "user_note": report.user_note,
        "created_at": report.created_at.isoformat(),
    }
    with open(BUG_QUEUE_PATH, "a") as f:
        f.write(json.dumps(entry) + "\n")
    return {"report_id": report.id}


MASTERY_WINDOW = 20  # rolling window size

@app.get("/stats")
def get_stats(user_id: int = 1, db: Session = Depends(get_db)):
    rows = (
        db.query(StoredProblem.topic_id, Attempt.was_correct)
        .join(Attempt, Attempt.card_id == StoredProblem.id)
        .filter(Attempt.user_id == user_id)
        .order_by(Attempt.id.desc())
        .all()
    )

    from collections import defaultdict
    buckets: dict[str, list[bool]] = defaultdict(list)
    for topic_id, was_correct in rows:
        if len(buckets[topic_id]) < MASTERY_WINDOW:
            buckets[topic_id].append(bool(was_correct))

    result = {}
    for topic_id, attempts in buckets.items():
        total   = len(attempts)
        correct = sum(attempts)
        result[topic_id] = {
            "total":       total,
            "correct":     correct,
            "mastery_pct": round(correct / total * 100) if total > 0 else 0,
        }
    return result


@app.get("/admin/bugs")
def list_bugs(db: Session = Depends(get_db)):
    reports = db.query(BugReport).order_by(BugReport.created_at.desc()).all()
    return [
        {
            "id": r.id,
            "problem_id": r.problem_id,
            "topic_id": r.topic_id,
            "problem_type": r.problem_type,
            "difficulty": r.difficulty,
            "user_answer": r.user_answer,
            "correct_answer": r.correct_answer,
            "user_note": r.user_note,
            "created_at": r.created_at.isoformat(),
        }
        for r in reports
    ]
