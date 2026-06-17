import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


class PDFReportGenerator:

    def generate(self, txn, investigation_result):

        os.makedirs("reports", exist_ok=True)

        transaction_id = txn["transaction_id"]

        file_path = f"reports/{transaction_id}_fraud_report.pdf"

        pdf = canvas.Canvas(file_path, pagesize=A4)

        width, height = A4
        y = height - 50

        pdf.setFont("Helvetica-Bold", 16)
        pdf.drawString(50, y, "Fraud Investigation Report")

        y -= 40

        pdf.setFont("Helvetica", 10)
        pdf.drawString(50, y, f"Generated At: {datetime.now()}")

        y -= 30

        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawString(50, y, "Transaction Details")

        y -= 25

        pdf.setFont("Helvetica", 10)

        transaction_fields = [
            "transaction_id",
            "customer_id",
            "amount",
            "merchant",
            "country",
            "city",
            "device",
            "device_id",
            "ip_country",
            "hour"
        ]

        for field in transaction_fields:
            pdf.drawString(50, y, f"{field}: {txn.get(field)}")
            y -= 18

        y -= 15

        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawString(50, y, "Final Decision")

        y -= 25

        pdf.setFont("Helvetica", 10)
        pdf.drawString(50, y, f"Decision: {investigation_result['decision']}")
        y -= 18
        pdf.drawString(50, y, f"Risk Score: {investigation_result['risk_score']}")
        y -= 18

        if "action" in investigation_result:
            pdf.drawString(
                50,
                y,
                f"Recommended Action: {investigation_result['action']['recommended_action']}"
            )
            y -= 18
            pdf.drawString(
                50,
                y,
                f"Case Priority: {investigation_result['action']['case_priority']}"
            )
            y -= 25

        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawString(50, y, "Agent Findings")

        y -= 25

        pdf.setFont("Helvetica", 9)

        for agent_result in investigation_result["agent_results"]:

            pdf.setFont("Helvetica-Bold", 10)
            pdf.drawString(
                50,
                y,
                f"{agent_result['agent']} | Risk Score: {agent_result['risk_score']}"
            )

            y -= 18

            pdf.setFont("Helvetica", 9)

            for reason in agent_result["reasons"]:
                pdf.drawString(70, y, f"- {reason}")
                y -= 15

                if y < 80:
                    pdf.showPage()
                    y = height - 50

            y -= 8

        if "ml_explanation" in investigation_result:

            pdf.setFont("Helvetica-Bold", 12)
            pdf.drawString(50, y, "ML Explainability")

            y -= 25

            pdf.setFont("Helvetica", 9)

            for exp in investigation_result["ml_explanation"].get(
                "ml_explanations",
                []
            ):
                pdf.drawString(70, y, f"- {exp}")
                y -= 15

                if y < 80:
                    pdf.showPage()
                    y = height - 50

        y -= 15

        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawString(50, y, "Compliance Status")

        y -= 25

        pdf.setFont("Helvetica", 10)
        pdf.drawString(
            50,
            y,
            f"Compliance: {investigation_result['compliance']['status']}"
        )

        y -= 30

        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawString(50, y, "Explanation")

        y -= 25

        pdf.setFont("Helvetica", 9)

        explanation = investigation_result["explanation"]

        lines = [
            explanation[i:i+95]
            for i in range(0, len(explanation), 95)
        ]

        for line in lines:
            pdf.drawString(50, y, line)
            y -= 15

            if y < 80:
                pdf.showPage()
                y = height - 50

        pdf.save()

        return file_path