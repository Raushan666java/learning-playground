"""Track completion of lesson reading independently from assessment scores."""

import sqlalchemy as sa
from alembic import op

revision = "0004_lesson_study"
down_revision = "0003_preparations"


def upgrade():
    op.create_table(
        "lesson_study",
        sa.Column("lesson_id", sa.String(32), primary_key=True),
        sa.Column("studied_at", sa.DateTime(), nullable=False),
    )


def downgrade():
    op.drop_table("lesson_study")
