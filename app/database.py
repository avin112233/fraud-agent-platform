import sqlite3


def create_connection():
    conn = sqlite3.connect("fraud_audit.db")
    return conn


def create_audit_table():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            transaction_id TEXT,
            risk_score REAL,
            decision TEXT,
            explanation TEXT,
            compliance_status TEXT,
            recommended_action TEXT,
            case_priority TEXT
        )
    """)

    conn.commit()
    conn.close()