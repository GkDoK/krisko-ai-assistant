from alembic import op
import sqlalchemy as sa
from pgvector.sqlalchemy import Vector

revision = "0002_documents"
down_revision = "0001_vector"
branch_labels = None
depends_on = None

def upgrade():
    op.create_table("documents", sa.Column("id", sa.Uuid(), primary_key=True), sa.Column("title", sa.String(200), nullable=False), sa.Column("content_hash", sa.String(64), nullable=False, unique=True))
    op.create_table("chunks", sa.Column("id", sa.Uuid(), primary_key=True), sa.Column("document_id", sa.Uuid(), sa.ForeignKey("documents.id", ondelete="CASCADE"), nullable=False), sa.Column("position", sa.Integer(), nullable=False), sa.Column("content", sa.Text(), nullable=False), sa.Column("embedding", Vector(384), nullable=True), sa.UniqueConstraint("document_id", "position"))

def downgrade():
    op.drop_table("chunks")
    op.drop_table("documents")
