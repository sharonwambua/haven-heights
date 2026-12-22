"""units belong to a landlord

Revision ID: 0004
Revises: 0003
"""
from alembic import op
import sqlalchemy as sa

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None


def upgrade() -> None:
    found = sa.inspect(op.get_bind()).get_unique_constraints("units")
    old = next((c["name"] for c in found if c["column_names"] == ["unit_number"]), None)
    naming = {"uq": "uq_%(table_name)s_%(column_0_name)s"}
    with op.batch_alter_table("units", naming_convention=naming) as batch:
        batch.drop_constraint(old or "uq_units_unit_number", type_="unique")
        batch.add_column(sa.Column("landlord_id", sa.Integer(), nullable=True))
        batch.create_foreign_key("fk_units_landlord", "users", ["landlord_id"], ["id"])
        batch.create_unique_constraint("uq_units_landlord_number", ["landlord_id", "unit_number"])
        batch.create_index("ix_units_landlord_id", ["landlord_id"])
