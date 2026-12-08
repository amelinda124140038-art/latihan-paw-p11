"""tambah kolom deskripsi

Revision ID: 4577dfb99258
Revises: 0f5a59892a12
Create Date: 2026-12-08 17:08:05.614048

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4577dfb99258'
down_revision: Union[str, Sequence[str], None] = '0f5a59892a12'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('matkul', sa.Column('deskripsi', sa.Text(), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('matkul', 'deskripsi')