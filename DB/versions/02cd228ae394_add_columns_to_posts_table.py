"""add columns to posts table

Revision ID: 02cd228ae394
Revises: 7cede86ef9cf
Create Date: 2026-03-14 18:14:05.454624

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '02cd228ae394'
down_revision: Union[str, Sequence[str], None] = '7cede86ef9cf'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts',sa.Column('pub',sa.Boolean(),nullable=False,server_default='True'))
    op.add_column('posts',sa.Column('created_at',sa.TIMESTAMP(timezone=True),nullable=False,server_default=sa.text('now()')))
    pass


def downgrade() -> None:
    op.drop_column('posts','pub')
    op.drop_column('posts','created_at')
    pass
