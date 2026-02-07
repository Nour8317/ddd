"""change po id type to integer

Revision ID: 4066db8098c6
Revises: a1f1e1a31b30
Create Date: 2026-02-02 12:19:58.942931

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4066db8098c6'
down_revision: Union[str, Sequence[str], None] = 'a1f1e1a31b30'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
