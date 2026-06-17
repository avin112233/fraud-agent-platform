import pandas as pd
from datetime import datetime
import os


class AuditLogger:

    def log(self, txn, investigation_result):

        audit_record = {

            "timestamp": datetime.now(),

            "transaction_id": txn["transaction_id"],

            "risk_score": investigation_result["risk_score"],

            "decision": investigation_result["decision"],

            "explanation": investigation_result["explanation"]

        }

        audit_df = pd.DataFrame([audit_record])

        file_name = "audit_logs.csv"

        if os.path.exists(file_name):

            audit_df.to_csv(
                file_name,
                mode="a",
                header=False,
                index=False
            )

        else:

            audit_df.to_csv(
                file_name,
                index=False
            )

        print("\nAudit log saved successfully.")