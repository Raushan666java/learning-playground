import os
from datetime import date, datetime, timedelta, timezone
from typing import Annotated

from fastapi import Depends, FastAPI
from pydantic import BaseModel, Field
from sqlalchemy import Boolean, Date, DateTime, Integer, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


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

    return app


def app_factory() -> FastAPI:
    return create_app(os.environ["DATABASE_URL"])
