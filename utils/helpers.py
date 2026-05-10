from fpdf import FPDF
import re

def clean_text(text):

    # Remove unsupported unicode symbols
    text = text.replace("₹", "Rs.")

    # Remove extra unsupported characters
    text = re.sub(r'[^\x00-\x7F]+', ' ', text)

    return text

def generate_pdf(user_query, result):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_auto_page_break(auto=True, margin=15)

    pdf.set_font("Arial", size=14)

    title = "NeuroCalc X AI Report"

    pdf.cell(200, 10, txt=title, ln=True)

    pdf.ln(10)

    user_query = clean_text(user_query)
    result = clean_text(result)

    pdf.multi_cell(
        0,
        10,
        txt=f"User Query:\n{user_query}"
    )

    pdf.ln(5)

    pdf.multi_cell(
        0,
        10,
        txt=f"AI Result:\n{result}"
    )

    output_path = "NeuroCalcX_Report.pdf"

    pdf.output(output_path)

    return output_path