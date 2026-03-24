"""add title column

Revision ID: 0d87ae7acc44
Revises: ec8787a04fa4
Create Date: 2026-03-14 17:28:51.299956

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0d87ae7acc44'
down_revision: Union[str, Sequence[str], None] = 'ec8787a04fa4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts',sa.Column('content',sa.String(),nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('posts','content')
    pass
