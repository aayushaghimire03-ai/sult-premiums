
import sqlite3

DB_NAME = "insurance.db"


def init_db():
    """Create the policies table if it doesn't exist."""

    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS policies (
                policy_id INTEGER PRIMARY KEY AUTOINCREMENT,
                issue_age INTEGER NOT NULL,
                insurance_type TEXT NOT NULL,
                policy_term INTEGER,
                sum_assured REAL NOT NULL,
                interest_rate REAL NOT NULL,
                annual_premium REAL NOT NULL,
                purchase_date TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)


def insert_policy(
    issue_age,
    insurance_type,
    policy_term,
    sum_assured,
    interest_rate,
    annual_premium
):
    """Insert a purchased policy into the database."""

    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO policies (
                issue_age,
                insurance_type,
                policy_term,
                sum_assured,
                interest_rate,
                annual_premium
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            issue_age,
            insurance_type,
            policy_term,
            sum_assured,
            interest_rate,
            annual_premium
        ))

        return cursor.lastrowid


def get_policies():
    """Retrieve all stored policies."""

    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM policies ORDER BY policy_id DESC")

        return [dict(row) for row in cursor.fetchall()]


