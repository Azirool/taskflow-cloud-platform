
from sqlalchemy import text

from app.database import engine


def main():
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT current_database(), current_user")
        )

        row = result.one()

        print("Database connection successful")
        print(f"Database: {row[0]}")
        print(f"User: {row[1]}")

        tasks = connection.execute(
            text("SELECT id, title, status FROM tasks ORDER BY id")
        )

        print("\nExisting tasks:")

        for task in tasks:
            print(f"{task.id} | {task.title} | {task.status}")


if __name__ == "__main__":
    main()
