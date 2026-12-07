import os
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from sqlalchemy import Boolean, Date, DateTime, Integer, String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

from catalog import LESSONS


class Base(DeclarativeBase):
    pass


class Attempt(Base):
    __tablename__ = "learning_attempts"

    id: Mapped[int] = mapped_column(primary_key=True)
    exercise_version: Mapped[int] = mapped_column(Integer)
    carry_a: Mapped[int] = mapped_column(Integer)
    best_a: Mapped[int] = mapped_column(Integer)
    carry_b: Mapped[int] = mapped_column(Integer)
    best_b: Mapped[int] = mapped_column(Integer)
    restarted_b: Mapped[bool] = mapped_column(Boolean)
    score: Mapped[int] = mapped_column(Integer)
    submitted_at: Mapped[datetime] = mapped_column(DateTime)
    next_review: Mapped[date] = mapped_column(Date)


AnswerInt = Annotated[int, Field(strict=True, ge=-10_000, le=10_000)]


class StudyAttempt(Base):
    __tablename__ = "study_attempts"

    id: Mapped[int] = mapped_column(primary_key=True)
    lesson_id: Mapped[str] = mapped_column(String(32), index=True)
    mode: Mapped[str] = mapped_column(String(12))
    score: Mapped[int] = mapped_column(Integer)
    possible: Mapped[int] = mapped_column(Integer)
    submitted_at: Mapped[datetime] = mapped_column(DateTime)
    next_review: Mapped[date] = mapped_column(Date)


class Submission(BaseModel):
    mode: Annotated[str, Field(pattern="^(practice|review)$")]
    answers: Annotated[list[AnswerInt], Field(min_length=2, max_length=2)]


class Answers(BaseModel):
    carry_a: AnswerInt
    best_a: AnswerInt
    carry_b: AnswerInt
    best_b: AnswerInt
    restarted_b: Annotated[bool, Field(strict=True)]


PROMPTS = {
    "Drill A": [4, -1, 2],
    "Drill B": [3, -5, 6],
}

EXPECTED = {
    "carry_a": (5, "Drill A: the best sum ending at the last number is 5."),
    "best_a": (5, "Drill A: the best sum seen anywhere is 5."),
    "carry_b": (6, "Drill B: the best sum ending at the last number is 6."),
    "best_b": (6, "Drill B: 6 alone beats every earlier subarray."),
    "restarted_b": (True, "Drill B: restart at 6 because the previous running sum is negative."),
}


def create_app(database_url: str) -> FastAPI:
    engine = create_engine(database_url, pool_pre_ping=True)
    app = FastAPI(title="Learning Playground")

    def database():
        with Session(engine) as session:
            yield session

    @app.get("/api/dashboard")
    def dashboard(session: Session = Depends(database)):
        attempts = session.scalars(select(Attempt).order_by(Attempt.id.desc()).limit(10)).all()
        return {
            "lesson": {
                "title": "Kadane's algorithm",
                "url": "https://github.com/Raushan666java/learning-playground/blob/main/03-dsa/01-arrays-strings/day04-prefix-sum-kadane.md",
                "prompts": PROMPTS,
            },
            "attempts": [
                {
                    "id": attempt.id,
                    "score": attempt.score,
                    "possible": len(EXPECTED),
                    "next_review": attempt.next_review,
                    "submitted_at": attempt.submitted_at.isoformat() + "Z",
                }
                for attempt in attempts
            ],
        }

    @app.post("/api/attempts", status_code=201)
    def submit_attempt(answers: Answers, session: Session = Depends(database)):
        submitted = answers.model_dump()
        feedback = [
            {"correct": submitted[field] == expected, "explanation": explanation}
            for field, (expected, explanation) in EXPECTED.items()
        ]
        score = sum(item["correct"] for item in feedback)
        now = datetime.now(timezone.utc)
        next_review = now.date() + timedelta(days=3 if score == len(EXPECTED) else 1)
        attempt = Attempt(
            **submitted,
            exercise_version=1,
            score=score,
            submitted_at=now.replace(tzinfo=None),
            next_review=next_review,
        )
        session.add(attempt)
        session.commit()
        return {
            "id": attempt.id,
            "score": score,
            "possible": len(EXPECTED),
            "next_review": next_review,
            "feedback": feedback,
        }

    def study_history(attempt):
        return {
            "lesson_id": attempt.lesson_id,
            "mode": attempt.mode,
            "score": attempt.score,
            "possible": attempt.possible,
            "next_review": attempt.next_review,
            "submitted_at": attempt.submitted_at.isoformat() + "Z",
        }

    @app.get("/api/study")
    def study(session: Session = Depends(database)):
        now = datetime.now(timezone.utc)
        attempts = session.scalars(select(StudyAttempt).order_by(StudyAttempt.id.desc())).all()
        legacy = session.scalars(select(Attempt).order_by(Attempt.id.desc())).all()
        history = [study_history(attempt) for attempt in attempts]
        history.extend(
            {
                "lesson_id": "kadane",
                "mode": "practice",
                "score": attempt.score,
                "possible": len(EXPECTED),
                "next_review": attempt.next_review,
                "submitted_at": attempt.submitted_at.isoformat() + "Z",
            }
            for attempt in legacy
        )
        history.sort(key=lambda attempt: attempt["submitted_at"], reverse=True)
        cards = []
        for lesson_id, lesson in LESSONS.items():
            latest = next((row for row in history if row["lesson_id"] == lesson_id), None)
            due = bool(latest and latest["next_review"] <= now.date())
            status = "Not started"
            if latest:
                passed = latest["score"] == latest["possible"]
                status = "Needs practice" if not passed else (
                    "Confirmed on retest" if latest["mode"] == "review" else "Practice passed"
                )
            cards.append({
                "id": lesson_id,
                "title": lesson["title"],
                "track": lesson["track"],
                "link": lesson["link"],
                "objective": lesson["objective"],
                "status": status,
                "next_review": latest["next_review"] if latest else None,
                "review_due": due,
            })
        week_start = (now - timedelta(days=7)).isoformat()
        weekly = [row for row in history if row["submitted_at"][:19] >= week_start[:19]]
        return {
            "lessons": cards,
            "history": history[:20],
            "weekly": {
                "attempts": len(weekly),
                "passed": sum(row["score"] == row["possible"] for row in weekly),
                "confirmed": sum(card["status"] == "Confirmed on retest" for card in cards),
                "due": sum(card["review_due"] for card in cards),
            },
        }

    @app.get("/api/study/{lesson_id}/{mode}")
    def get_questions(lesson_id: str, mode: str):
        if lesson_id not in LESSONS or mode not in {"practice", "review"}:
            raise HTTPException(404, "Assessment not found")
        return {"questions": [question for question, _, _ in LESSONS[lesson_id][mode]]}

    @app.post("/api/study/{lesson_id}/attempts", status_code=201)
    def save_study_attempt(lesson_id: str, submission: Submission, session: Session = Depends(database)):
        lesson = LESSONS.get(lesson_id)
        if not lesson:
            raise HTTPException(404, "Lesson not found")
        now = datetime.now(timezone.utc)
        if submission.mode == "review":
            latest = session.scalar(
                select(StudyAttempt).where(StudyAttempt.lesson_id == lesson_id)
                .order_by(StudyAttempt.id.desc()).limit(1)
            )
            if lesson_id == "kadane" and latest is None:
                latest = session.scalar(select(Attempt).order_by(Attempt.id.desc()).limit(1))
            possible = len(EXPECTED) if isinstance(latest, Attempt) else latest.possible if latest else 0
            if not latest or latest.score != possible or latest.next_review > now.date():
                raise HTTPException(409, "Pass the practice and wait until your review date.")
        questions = lesson[submission.mode]
        feedback = [
            {"correct": answer == expected, "explanation": explanation}
            for answer, (_, expected, explanation) in zip(submission.answers, questions)
        ]
        score = sum(item["correct"] for item in feedback)
        interval = 1 if score < len(questions) else (7 if submission.mode == "review" else 3)
        attempt = StudyAttempt(
            lesson_id=lesson_id, mode=submission.mode, score=score, possible=len(questions),
            submitted_at=now.replace(tzinfo=None), next_review=now.date() + timedelta(days=interval),
        )
        session.add(attempt)
        session.commit()
        return {**study_history(attempt), "feedback": feedback}

    frontend = Path(__file__).resolve().parent.parent / "frontend" / "dist"
    if (frontend / "index.html").is_file():
        app.mount("/", StaticFiles(directory=frontend, html=True), name="frontend")

    return app


def app_factory() -> FastAPI:
    return create_app(os.environ["DATABASE_URL"])
