from fpdf import FPDF
import os
from datetime import datetime

def generate_pdf_report(data):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font("Arial", size=16)

    pdf.cell(200, 10,
             txt="NeuroCalc X AI Report",
             ln=True)

    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10,
             txt=f"Generated: {datetime.now()}",
             ln=True)

    pdf.ln(10)

    for key, value in data.items():

        pdf.multi_cell(
            0,
            10,
            txt=f"{key}: {value}"
        )
    os.makedirs("reports", exist_ok=True)
    file_name = "reports/financial_report.pdf"

    pdf.output(file_name)

    return file_name