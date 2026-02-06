"""Add custom_map table

Revision ID: a6b4f822ea31
Revises: bc5d014a0692
Create Date: 2026-02-06 11:59:14.922915

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a6b4f822ea31'
down_revision: Union[str, Sequence[str], None] = 'bc5d014a0692'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Drop existing table if it exists (handling the weird state)
    try:
        op.drop_table('custom_maps')
    except Exception:
        pass

    op.create_table('custom_maps',
        sa.Column('id', sa.Integer(), nullable=False, autoincrement=True),
        sa.Column('sha1', sa.String(), nullable=False),
        sa.Column('file_name', sa.String(), nullable=False),
        sa.Column('game_id', sa.String(), nullable=False),
        sa.Column('file_path', sa.String(), nullable=False),
        sa.Column('file_size', sa.Integer(), nullable=False),
        sa.Column('upload_time', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_custom_maps_sha1'), 'custom_maps', ['sha1'], unique=True)
    op.create_index(op.f('ix_custom_maps_game_id'), 'custom_maps', ['game_id'], unique=False)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('custom_maps')
