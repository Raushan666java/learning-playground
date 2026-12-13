import os
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Annotated
from uuid import uuid4

from fastapi import Depends, FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, HttpUrl, StringConstraints, model_validator
from sqlalchemy import JSON, Boolean, Date, DateTime, ForeignKey, Integer, String, create_engine, select
from sqlalchemy.dialects.mysql import insert
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

from catalog import LESSONS
from tech_ops import TECH_OPS_LESSONS

BUILT_IN_PREPARATIONS = {
    "starter": ("AI backend interview prep", LESSONS),
    "tech-ops": ("Tech Operations · 15 days", TECH_OPS_LESSONS),
}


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


class Preparation(Base):
    __tablename__ = "preparations"
    id: Mapped[str] = mapped_column(String(32), primary_key=True)
    title: Mapped[str] = mapped_column(String(120))


class PreparationLesson(Base):
    __tablename__ = "preparation_lessons"
    id: Mapped[str] = mapped_column(String(32), primary_key=True)
    preparation_id: Mapped[str] = mapped_column(ForeignKey("preparations.id"), index=True)
    position: Mapped[int] = mapped_column(Integer)
    content: Mapped[dict] = mapped_column(JSON)


class LessonStudy(Base):
    __tablename__ = "lesson_study"
    lesson_id: Mapped[str] = mapped_column(String(32), primary_key=True)
    studied_at: Mapped[datetime] = mapped_column(DateTime)


ShortText = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=120)]
StudyText = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=500)]


class StudyCard(BaseModel):
    question: StudyText
    answer: StudyText


class LessonInput(BaseModel):
    title: ShortText
    objective: StudyText
    link: HttpUrl | None = None
    practice: StudyCard
    review: StudyCard

    @model_validator(mode="after")
    def distinct_questions(self):
        if self.practice.question.casefold() == self.review.question.casefold():
            raise ValueError("Use a different prompt for the delayed retest.")
        return self


class PreparationInput(BaseModel):
    title: ShortText
    lesson: LessonInput


class Submission(BaseModel):
    mode: Annotated[str, Field(pattern="^(practice|review)$")]
    answers: Annotated[list[AnswerInt | StudyText], Field(min_length=1, max_length=2)]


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

    def custom_lesson(row: PreparationLesson, title: str):
        content = row.content
        return {
            **content,
            "track": title,
            "answer_kind": "text",
            **{
                mode: [(content[mode]["question"], content[mode]["answer"],
                        f'Expected answer: {content[mode]["answer"]}')]
                for mode in ("practice", "review")
            },
        }

    def lookup_lesson(lesson_id: str, session: Session):
        for _, lessons in BUILT_IN_PREPARATIONS.values():
            if lesson_id in lessons:
                return lessons[lesson_id]
        row = session.get(PreparationLesson, lesson_id)
        if row is None:
            raise HTTPException(404, "Lesson not found")
        return custom_lesson(row, session.get(Preparation, row.preparation_id).title)

    def append_lesson(session: Session, preparation: Preparation, lesson: LessonInput, position: int):
        row = PreparationLesson(id=uuid4().hex, preparation_id=preparation.id,
                                position=position, content=lesson.model_dump(mode="json"))
        session.add(row)
        return row.id

    @app.get("/api/preparations")
    def list_preparations(session: Session = Depends(database)):
        rows = session.scalars(select(Preparation).order_by(Preparation.title, Preparation.id)).all()
        built_in = [{"id": key, "title": title, "editable": False}
                    for key, (title, _) in BUILT_IN_PREPARATIONS.items()]
        return built_in + [{"id": row.id, "title": row.title, "editable": True} for row in rows]

    @app.post("/api/preparations", status_code=201)
    def create_preparation(payload: PreparationInput, session: Session = Depends(database)):
        plan = Preparation(id=uuid4().hex, title=payload.title)
        session.add(plan)
        session.flush()
        lesson_id = append_lesson(session, plan, payload.lesson, 1)
        session.commit()
        return {"id": plan.id, "title": payload.title, "editable": True, "lesson_id": lesson_id}

    @app.post("/api/preparations/{preparation_id}/lessons", status_code=201)
    def add_preparation_lesson(preparation_id: str, payload: LessonInput, session: Session = Depends(database)):
        plan = session.scalar(select(Preparation).where(Preparation.id == preparation_id).with_for_update())
        if plan is None:
            raise HTTPException(404, "Editable preparation not found")
        last = session.scalar(select(PreparationLesson.position)
                              .where(PreparationLesson.preparation_id == preparation_id)
                              .order_by(PreparationLesson.position.desc()).limit(1))
        lesson_id = append_lesson(session, plan, payload, (last or 0) + 1)
        session.commit()
        return {"lesson_id": lesson_id}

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
    def study(preparation_id: str = "starter", session: Session = Depends(database)):
        now = datetime.now(timezone.utc)
        if preparation_id in BUILT_IN_PREPARATIONS:
            _, lessons = BUILT_IN_PREPARATIONS[preparation_id]
        else:
            plan = session.get(Preparation, preparation_id)
            if plan is None:
                raise HTTPException(404, "Preparation not found")
            rows = session.scalars(select(PreparationLesson)
                                   .where(PreparationLesson.preparation_id == preparation_id)
                                   .order_by(PreparationLesson.position)).all()
            lessons = {row.id: custom_lesson(row, plan.title) for row in rows}
        attempts = session.scalars(select(StudyAttempt).where(StudyAttempt.lesson_id.in_(lessons))
                                   .order_by(StudyAttempt.id.desc())).all()
        legacy = session.scalars(select(Attempt).order_by(Attempt.id.desc())).all() if preparation_id == "starter" else []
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
        studied = set(session.scalars(select(LessonStudy.lesson_id).where(LessonStudy.lesson_id.in_(lessons))))
        cards = []
        for lesson_id, lesson in lessons.items():
            latest = next((row for row in history if row["lesson_id"] == lesson_id), None)
            due = bool(latest and latest["next_review"] <= now.date())
            status = "Studied" if lesson_id in studied else "Not started"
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
                "reading": lesson.get("reading"),
                "lab": lesson.get("lab"),
                "studied": lesson_id in studied,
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
                "studied": len(studied),
            },
        }

    @app.put("/api/study/{lesson_id}/studied")
    def mark_studied(lesson_id: str, session: Session = Depends(database)):
        lookup_lesson(lesson_id, session)
        now = datetime.now(timezone.utc).replace(tzinfo=None)
        statement = insert(LessonStudy).values(lesson_id=lesson_id, studied_at=now)
        session.execute(statement.on_duplicate_key_update(studied_at=LessonStudy.studied_at))
        session.commit()
        return {"studied": True}

    @app.get("/api/study/{lesson_id}/{mode}")
    def get_questions(lesson_id: str, mode: str, session: Session = Depends(database)):
        if mode not in {"practice", "review"}:
            raise HTTPException(404, "Assessment not found")
        lesson = lookup_lesson(lesson_id, session)
        return {"questions": [question for question, _, _ in lesson[mode]],
                "answer_kind": lesson.get("answer_kind", "number")}

    @app.post("/api/study/{lesson_id}/attempts", status_code=201)
    def save_study_attempt(lesson_id: str, submission: Submission, session: Session = Depends(database)):
        lesson = lookup_lesson(lesson_id, session)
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
        if len(submission.answers) != len(questions):
            raise HTTPException(422, "Answer every question before submitting.")
        text_answers = lesson.get("answer_kind") == "text"
        expected_type = str if text_answers else int
        if any(not isinstance(answer, expected_type) for answer in submission.answers):
            raise HTTPException(422, "Use the answer format shown in the assessment.")

        def normalize(answer):
            return " ".join(answer.casefold().split()) if text_answers else answer

        feedback = [
            {"correct": normalize(answer) == normalize(expected), "explanation": explanation}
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
