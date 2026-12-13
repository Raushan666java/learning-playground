"""Store first lesson attempts and their review dates."""

import sqlalchemy as sa
from alembic import op


revision = "0001_attempts"
down_revision = None


def upgrade():
    op.create_table(
        "learning_attempts",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("exercise_version", sa.Integer(), nullable=False),
        sa.Column("carry_a", sa.Integer(), nullable=False),
        sa.Column("best_a", sa.Integer(), nullable=False),
        sa.Column("carry_b", sa.Integer(), nullable=False),
        sa.Column("best_b", sa.Integer(), nullable=False),
        sa.Column("restarted_b", sa.Boolean(), nullable=False),
        sa.Column("score", sa.Integer(), nullable=False),
        sa.Column("submitted_at", sa.DateTime(), nullable=False),
        sa.Column("next_review", sa.Date(), nullable=False),
    )


def downgrade():
    op.drop_table("learning_attempts")
