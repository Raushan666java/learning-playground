"""Store custom preparations and their assessment cards."""

import sqlalchemy as sa
from alembic import op

revision = "0003_preparations"
down_revision = "0002_study_attempts"


def upgrade():
    op.create_table(
        "preparations",
        sa.Column("id", sa.String(32), primary_key=True),
        sa.Column("title", sa.String(120), nullable=False),
    )
    op.create_table(
        "preparation_lessons",
        sa.Column("id", sa.String(32), primary_key=True),
        sa.Column("preparation_id", sa.String(32), sa.ForeignKey("preparations.id"), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.Column("content", sa.JSON(), nullable=False),
    )
    op.create_index("ix_preparation_lessons_preparation_id", "preparation_lessons", ["preparation_id"])


def downgrade():
    op.drop_table("preparation_lessons")
    op.drop_table("preparations")
