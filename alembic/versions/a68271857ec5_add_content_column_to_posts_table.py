"""add_content_column_to_posts_table

Revision ID: a68271857ec5
Revises: 3c091c9dcdff
Create Date: 2025-10-07 20:55:38.587374

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a68271857ec5'
down_revision: Union[str, Sequence[str], None] = '3c091c9dcdff'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade():
    op.drop_column('posts', 'content')
    pass
