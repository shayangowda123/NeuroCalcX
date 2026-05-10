from fpdf import FPDF
import datetime

def generate_ai_report(data, prediction, personality, scenarios):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font("Arial", "B", 22)

    pdf.cell(200, 10, "NeuroCalc X AI Financial Intelligence Report", ln=True)

    pdf.ln(10)

    pdf.set_font("Arial", "", 14)

    pdf.cell(200, 10, f"Generated: {datetime.datetime.now()}", ln=True)

    pdf.ln(10)

    pdf.set_font("Arial", "B", 18)

    pdf.cell(200, 10, "Executive Summary", ln=True)

    pdf.set_font("Arial", "", 12)

    summary = f"""
User shows {personality} financial behavior.

AI predicts future savings of Rs.{prediction['future_savings']}.

Financial risk score estimated at {prediction['risk_score']}%.

Potential savings growth detected through optimized expense management.
"""

    pdf.multi_cell(0, 8, summary)

    pdf.ln(5)

    pdf.set_font("Arial", "B", 18)

    pdf.cell(200, 10, "Financial Analysis", ln=True)

    pdf.set_font("Arial", "", 12)

    pdf.cell(200, 10, f"Salary: Rs.{data['salary']}", ln=True)

    pdf.cell(200, 10, f"Total Expense: Rs.{data['total_expense']}", ln=True)

    pdf.cell(200, 10, f"Savings: Rs.{data['savings']}", ln=True)

    pdf.ln(5)

    pdf.set_font("Arial", "B", 18)

    pdf.cell(200, 10, "AI Behavioral Analysis", ln=True)

    pdf.set_font("Arial", "", 12)

    pdf.multi_cell(
        0,
        8,
        f"""
AI classified user as: {personality}

Behavioral indicators suggest spending pattern analysis and financial discipline tracking.
"""
    )

    pdf.ln(5)

    pdf.set_font("Arial", "B", 18)

    pdf.cell(200, 10, "AI Financial Twin Simulation", ln=True)

    pdf.set_font("Arial", "", 12)

    pdf.multi_cell(
        0,
        8,
        f"""
Job Loss Survival Months:
{scenarios['job_loss']['survival_months']}

Inflation Adjusted Expense:
Rs.{scenarios['inflation']['new_expense']}
"""
    )

    pdf.ln(5)

    pdf.set_font("Arial", "B", 18)

    pdf.cell(200, 10, "AI Recommendations", ln=True)

    recommendations = """
1. Maintain emergency fund for 6 months.
2. Reduce non-essential expenses.
3. Improve savings ratio above 30%.
4. Consider SIP investments for long-term wealth growth.
"""

    pdf.set_font("Arial", "", 12)

    pdf.multi_cell(0, 8, recommendations)

    pdf.output("NeuroCalcX_AI_Report.pdf")