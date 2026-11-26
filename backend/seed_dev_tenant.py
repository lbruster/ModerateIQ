
import uuid

from sqlalchemy import select

from app.db.session import SessionLocal
from app.db.models import Tenant, ModerationPolicyRecord


DEV_TENANT_ID = uuid.UUID(
    "00000000-0000-0000-0000-000000000001"
)


def seed_development_tenant():
    with SessionLocal() as db:

        tenant = db.get(Tenant, DEV_TENANT_ID)

        if tenant is None:
            tenant = Tenant(
                id=DEV_TENANT_ID,
                name="ModerateIQ Development"
            )

            db.add(tenant)

            # Insert the tenant before creating its policy.
            db.flush()

        policy = db.scalar(
            select(ModerationPolicyRecord).where(
                ModerationPolicyRecord.tenant_id == DEV_TENANT_ID
            )
        )

        if policy is None:
            policy = ModerationPolicyRecord(
                tenant_id=DEV_TENANT_ID,
                flag_threshold=0.70,
                reject_threshold=0.90,
                enabled_categories=["spam", "abuse"]
            )

            db.add(policy)

        db.commit()

        print("Development tenant is ready!")
        print(f"Tenant ID: {DEV_TENANT_ID}")
        print("Default moderation policy is ready!")


if __name__ == "__main__":
    seed_development_tenant()
