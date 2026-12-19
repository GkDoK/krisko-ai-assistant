from alembic import op

revision = "0001_vector"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.execute("CREATE EXTENSION IF NOT EXISTS vector")

def downgrade():
    # Preserve shared extension; it may be used by other tables.
    pass
