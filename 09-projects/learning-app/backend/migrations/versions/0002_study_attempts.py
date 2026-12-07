"""Add the multi-lesson assessment history."""

import sqlalchemy as sa
from alembic import op

revision = "0002_study_attempts"
down_revision = "0001_attempts"


def upgrade():
    op.create_table(
        "study_attempts",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("lesson_id", sa.String(32), nullable=False),
        sa.Column("mode", sa.String(12), nullable=False),
        sa.Column("score", sa.Integer(), nullable=False),
        sa.Column("possible", sa.Integer(), nullable=False),
        sa.Column("submitted_at", sa.DateTime(), nullable=False),
        sa.Column("next_review", sa.Date(), nullable=False),
    )
    op.create_index("ix_study_attempts_lesson_id", "study_attempts", ["lesson_id"])


def downgrade():
    op.drop_table("study_attempts")
