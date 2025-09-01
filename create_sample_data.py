from app.database import db_session, init_db
from app.models import Employee, ReviewCycle, User
from datetime import date, datetime


def create_sample_data():
    """Create sample data for testing the API"""

    print("🏗️  Creating sample data for Performance Management API...")

    try:
        # Clear existing data (optional - be careful in production!)
        print("Clearing existing data...")
        db_session.query(User).delete()
        db_session.query(ReviewCycle).delete()
        db_session.query(Employee).delete()
        db_session.commit()

        # Create sample employees (managers first, then subordinates)
        print("Creating sample employees...")

        # First, create managers (employees without manager_id)
        managers = [
            Employee(
                id=3,
                name="Charlie Brown",
                email="charlie.brown@company.com",
                department="Engineering",
                manager_id=None,
                hire_date=date(2019, 6, 1),
                role="Engineering Manager",
                is_deleted=False
            ),
            Employee(
                id=5,
                name="Eve Adams",
                email="eve.adams@company.com",
                department="Marketing",
                manager_id=None,
                hire_date=date(2018, 12, 5),
                role="Marketing Manager",
                is_deleted=False
            )
        ]

        for manager in managers:
            db_session.add(manager)

        # Commit managers first
        db_session.commit()

        # Then create subordinates
        subordinates = [
            Employee(
                id=1,
                name="Alice Johnson",
                email="alice.johnson@company.com",
                department="Engineering",
                manager_id=3,
                hire_date=date(2020, 1, 15),
                role="Senior Developer",
                is_deleted=False
            ),
            Employee(
                id=2,
                name="Bob Williams",
                email="bob.williams@company.com",
                department="Engineering",
                manager_id=3,
                hire_date=date(2021, 3, 10),
                role="Developer",
                is_deleted=False
            ),
            Employee(
                id=4,
                name="Diana Prince",
                email="diana.prince@company.com",
                department="Marketing",
                manager_id=5,
                hire_date=date(2020, 9, 20),
                role="Marketing Specialist",
                is_deleted=False
            )
        ]

        for subordinate in subordinates:
            db_session.add(subordinate)        # Create sample review cycles
        print("Creating sample review cycles...")
        review_cycles = [
            ReviewCycle(
                id=1,
                name="Q1 2024 Review",
                start_date=date(2024, 1, 1),
                end_date=date(2024, 3, 31),
                status="closed"
            ),
            ReviewCycle(
                id=2,
                name="Q2 2024 Review",
                start_date=date(2024, 4, 1),
                end_date=date(2024, 6, 30),
                status="closed"
            ),
            ReviewCycle(
                id=3,
                name="Q3 2024 Review",
                start_date=date(2024, 7, 1),
                end_date=date(2024, 9, 30),
                status="active"
            )
        ]

        for cycle in review_cycles:
            db_session.add(cycle)

        # Create sample users
        print("Creating sample users...")
        users = [
            User(
                id=1,
                employee_id=1,
                username="alice",
                password_hash="hashed_password_1",
                role="employee"
            ),
            User(
                id=2,
                employee_id=2,
                username="bob",
                password_hash="hashed_password_2",
                role="employee"
            ),
            User(
                id=3,
                employee_id=3,
                username="charlie",
                password_hash="hashed_password_3",
                role="manager"
            ),
            User(
                id=4,
                employee_id=4,
                username="diana",
                password_hash="hashed_password_4",
                role="employee"
            ),
            User(
                id=5,
                employee_id=5,
                username="eve",
                password_hash="hashed_password_5",
                role="manager"
            ),
            User(
                id=6,
                employee_id=1,
                username="admin",
                password_hash="admin_password",
                role="hr"
            )
        ]

        for user in users:
            db_session.add(user)

        # Commit all changes
        db_session.commit()

        print("✅ Sample data created successfully!")
        print("\n📊 Created data summary:")
        print(f"   👥 Employees: {len(employees)}")
        print(f"   🔄 Review Cycles: {len(review_cycles)}")
        print(f"   👤 Users: {len(users)}")

        print("\n🔍 Sample employee data:")
        for emp in employees:
            print(
                f"   ID: {emp.id}, Name: {emp.name}, Department: {emp.department}, Role: {emp.role}")

        print("\n🔄 Sample review cycles:")
        for cycle in review_cycles:
            print(
                f"   ID: {cycle.id}, Name: {cycle.name}, Status: {cycle.status}")

        print("\n✨ You can now test the API with real data!")
        print("   Try creating a review with employee_id: 1, reviewer_id: 2, cycle_id: 1")

        return True

    except Exception as e:
        print(f"❌ Error creating sample data: {e}")
        db_session.rollback()
        return False


def reset_database():
    """Reset database with fresh sample data"""
    print("🔄 Resetting database...")

    # Initialize database tables
    init_db()

    # Create sample data
    success = create_sample_data()

    if success:
        print("\n🎉 Database reset complete! Ready for testing.")
    else:
        print("\n❌ Database reset failed!")

    return success


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "reset":
        reset_database()
    else:
        create_sample_data()
