from app.core.security import hash_password
from app.db.database import SessionLocal
from app.models.user import User


def create_admin():
    db = SessionLocal()

    try:
        email = "admin@dealership.com"

        existing_user = (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

        if existing_user:
            existing_user.role = "ADMIN"
            db.commit()

            print("Existing user updated to ADMIN.")
            print(f"Email: {existing_user.email}")
            print(f"Role: {existing_user.role}")

            return

        admin = User(
            name="Dealership Admin",
            email=email,
            password_hash=hash_password("AdminPassword123"),
            role="ADMIN",
        )

        db.add(admin)
        db.commit()
        db.refresh(admin)

        print("Admin user created successfully.")
        print(f"Email: {admin.email}")
        print("Password: AdminPassword123")
        print(f"Role: {admin.role}")

    finally:
        db.close()


if __name__ == "__main__":
    create_admin()