from datetime import datetime

from app.database import create_connection, create_audit_table


class SQLiteAuditLogger:

    def log(self, txn, investigation_result):

        create_audit_table()

        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO audit_logs (
                timestamp,
                transaction_id,
                risk_score,
                decision,
                explanation,
                compliance_status,
                recommended_action,
                case_priority
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            str(datetime.now()),
            txn["transaction_id"],
            investigation_result["risk_score"],
            investigation_result["decision"],
            investigation_result["explanation"],
            investigation_result["compliance"]["status"],
            investigation_result["action"]["recommended_action"],
            investigation_result["action"]["case_priority"]
        ))

        conn.commit()
        conn.close()

        print("\nSQLite audit log saved successfully.")