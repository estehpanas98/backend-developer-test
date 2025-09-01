import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()


def execute_sql_schema():
    """Execute SQL schema to create database and tables"""
    print("🗄️  Setting up database schema...")

    try:
        # Connect to MySQL server (without specifying database)
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )

        cursor = connection.cursor()

        # Read schema.sql file
        with open('schema.sql', 'r', encoding='utf-8') as file:
            sql_commands = file.read()

        # Split commands by semicolon and execute each
        commands = [cmd.strip()
                    for cmd in sql_commands.split(';') if cmd.strip()]

        for command in commands:
            if command:
                print(f"Executing: {command[:50]}...")
                cursor.execute(command)
                connection.commit()

        print("✅ Database schema created successfully!")

        cursor.close()
        connection.close()
        return True

    except Exception as e:
        print(f"❌ Error setting up database schema: {e}")
        return False


def insert_sample_data():
    """Insert sample data directly using SQL"""
    print("📊 Inserting sample data...")

    try:
        # Connect to the performance_management_db database
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME", "performance_management_db")
        )

        cursor = connection.cursor()

        # Insert employees (managers first)
        print("Inserting employees...")
        employees_sql = """
        INSERT INTO employees (id, name, email, department, manager_id, hire_date, `role`, is_deleted) VALUES
        (3, 'Charlie Brown', 'charlie.brown@company.com', 'Engineering', NULL, '2019-06-01', 'Engineering Manager', FALSE),
        (5, 'Eve Adams', 'eve.adams@company.com', 'Marketing', NULL, '2018-12-05', 'Marketing Manager', FALSE),
        (1, 'Alice Johnson', 'alice.johnson@company.com', 'Engineering', 3, '2020-01-15', 'Senior Developer', FALSE),
        (2, 'Bob Williams', 'bob.williams@company.com', 'Engineering', 3, '2021-03-10', 'Developer', FALSE),
        (4, 'Diana Prince', 'diana.prince@company.com', 'Marketing', 5, '2020-09-20', 'Marketing Specialist', FALSE);
        """
        cursor.execute(employees_sql)

        # Insert review cycles
        print("Inserting review cycles...")
        cycles_sql = """
        INSERT INTO review_cycles (id, name, start_date, end_date, status) VALUES
        (1, 'Q1 2024 Review', '2024-01-01', '2024-03-31', 'closed'),
        (2, 'Q2 2024 Review', '2024-04-01', '2024-06-30', 'closed'),
        (3, 'Q3 2024 Review', '2024-07-01', '2024-09-30', 'active');
        """
        cursor.execute(cycles_sql)

        # Insert users
        print("Inserting users...")
        users_sql = """
        INSERT INTO users (id, employee_id, username, password_hash, `role`) VALUES
        (1, 1, 'alice', 'hashed_password_1', 'employee'),
        (2, 2, 'bob', 'hashed_password_2', 'employee'),
        (3, 3, 'charlie', 'hashed_password_3', 'manager'),
        (4, 4, 'diana', 'hashed_password_4', 'employee'),
        (5, 5, 'eve', 'hashed_password_5', 'manager'),
        (6, 1, 'admin', 'admin_password', 'hr');
        """
        cursor.execute(users_sql)

        # Insert some sample goals
        print("Inserting sample goals...")
        goals_sql = """
        INSERT INTO goals (employee_id, cycle_id, description, target_date, status, progress) VALUES
        (1, 3, 'Complete advanced Python certification', '2024-09-30', 'in_progress', 75),
        (2, 3, 'Lead a development team project', '2024-09-15', 'in_progress', 50),
        (4, 3, 'Increase social media engagement by 25%', '2024-09-30', 'in_progress', 60);
        """
        cursor.execute(goals_sql)

        connection.commit()

        print("✅ Sample data inserted successfully!")

        # Verify data
        print("\n🔍 Verifying inserted data:")
        cursor.execute("SELECT COUNT(*) FROM employees")
        emp_count = cursor.fetchone()[0]
        print(f"   👥 Employees: {emp_count}")

        cursor.execute("SELECT COUNT(*) FROM review_cycles")
        cycle_count = cursor.fetchone()[0]
        print(f"   🔄 Review Cycles: {cycle_count}")

        cursor.execute("SELECT COUNT(*) FROM users")
        user_count = cursor.fetchone()[0]
        print(f"   👤 Users: {user_count}")

        cursor.execute("SELECT COUNT(*) FROM goals")
        goal_count = cursor.fetchone()[0]
        print(f"   🎯 Goals: {goal_count}")

        print("\n📋 Sample employees:")
        cursor.execute(
            "SELECT id, name, department, role FROM employees ORDER BY id")
        for row in cursor.fetchall():
            print(
                f"   ID: {row[0]}, Name: {row[1]}, Department: {row[2]}, Role: {row[3]}")

        print("\n📅 Sample review cycles:")
        cursor.execute(
            "SELECT id, name, status FROM review_cycles ORDER BY id")
        for row in cursor.fetchall():
            print(f"   ID: {row[0]}, Name: {row[1]}, Status: {row[2]}")

        cursor.close()
        connection.close()
        return True

    except Exception as e:
        print(f"❌ Error inserting sample data: {e}")
        return False


def setup_complete_database():
    """Complete database setup with schema and sample data"""
    print("🚀 Setting up complete database for Performance Management API...")
    print("=" * 60)

    # Step 1: Create schema
    if not execute_sql_schema():
        print("❌ Failed to create database schema")
        return False

    # Step 2: Insert sample data
    if not insert_sample_data():
        print("❌ Failed to insert sample data")
        return False

    print("\n" + "=" * 60)
    print("🎉 Database setup completed successfully!")
    print("\n✨ You can now test the API with:")
    print("   python test_api.py")
    print("\n🔗 API endpoints are ready at:")
    print("   http://localhost:5000")

    return True


if __name__ == "__main__":
    setup_complete_database()
