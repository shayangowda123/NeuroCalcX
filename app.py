import streamlit as st
import pandas as pd
import plotly.express as px

import os
import re

from dotenv import load_dotenv
from openai import OpenAI

from streamlit_option_menu import option_menu

from core.intent_detector import detect_intent

from core.memory_engine import (
    save_memory,
    load_memory,
    get_last_result
)

from core.fraud_detector import detect_fraud
from core.predictor import generate_ai_insights

from core.explanation_engine import financial_forecast
from core.calculator import (
    emi_simulator,
    financial_risk_timeline
)

from utils.helpers import generate_pdf

from modules.attendance import attendance_calc
from modules.gst import gst_calc
from modules.emi import emi_calc
from modules.percentage import percentage_calc
from modules.finance import budget_planner

# ORIGINAL ENGINES

from ml_engine import predict_future
from personality_engine import detect_personality
from scenario_engine import financial_twin_simulation
from report_engine import generate_ai_report

# ADVANCED AI ENGINES
from ai.scoring import calculate_financial_score
from ai.recommendation import generate_recommendations
from ai.forecasting import predict_future_savings
from ai.ml_model import predict_risk
from ai.report_generator import generate_pdf_report
from ai.parser import extract_financial_data


from database.storage import (
    save_history,
    get_history
)
# ---------------------------------------
# PAGE CONFIG
# ---------------------------------------

st.set_page_config(
    page_title="NeuroCalc X",
    page_icon="🧠",
    layout="wide"
)

# ---------------------------------------
# ENV
# ---------------------------------------

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# ---------------------------------------
# UI STYLING
# ---------------------------------------

st.markdown("""
<style>

.main {
    background-color: #050816;
    color: white;
}

.hero {
    background: linear-gradient(135deg,#0f172a,#1e293b);
    padding: 30px;
    border-radius: 25px;
    margin-bottom: 30px;
}

.big-title {
    font-size: 70px;
    font-weight: bold;
}

.ai-card {
    background: #111827;
    padding: 25px;
    border-radius: 20px;
    margin-top: 25px;
}

.insight-card {
    background: linear-gradient(135deg,#0f172a,#1d4ed8);
    padding: 20px;
    border-radius: 20px;
    margin-top: 15px;
}

.metric-card {
    background: #0f172a;
    padding: 20px;
    border-radius: 18px;
    text-align: center;
}

.stButton button {
    background: linear-gradient(90deg,#00c6ff,#0072ff);
    border: none;
    color: white;
    height: 50px;
    border-radius: 15px;
    width: 100%;
    font-size: 18px;
}

.stTextInput input {
    background-color: #111827;
    color: white;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------
# SIDEBAR
# ---------------------------------------

with st.sidebar:

    selected = option_menu(
        "NeuroCalc X",
        [
            "AI Assistant",
            "Forecasting",
            "Analytics",
            "History",
            "Reports",
            "About"
        ],
        icons=[
            "cpu",
            "graph-up-arrow",
            "bar-chart",
            "clock-history",
            "file-earmark-pdf",
            "info-circle"
        ],
        default_index=0
    )

# ---------------------------------------
# HERO SECTION
# ---------------------------------------

st.markdown("""
<div class="hero">
<div class="big-title">🧠 NeuroCalc X</div>
<p>AI Cognitive Financial Intelligence Platform</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------
# AI ASSISTANT
# ---------------------------------------

if selected == "AI Assistant":

    st.subheader("Ask NeuroCalc X")

    user_input = st.text_input(
        "Enter financial query",
        placeholder="Salary 80000 Rent 25000 Food 10000 Travel 5000"
    )

    # ---------------------------------------
    # AI EXECUTIVE ANALYSIS
    # ---------------------------------------

    if user_input:

        # ---------------------------------------
        # EXTRACT FINANCIAL DATA
        # ---------------------------------------

        result = extract_financial_data(user_input)

        salary = result.get("salary", 0)

        expenses = result.get("expenses", {})

        total_expenses = result.get("total_expenses", 0)

        savings = result.get("savings", 0)

        # ---------------------------------------
        # PREDICTION ENGINE
        # ---------------------------------------

        prediction = predict_future(
            salary,
            total_expenses
        )

        # ---------------------------------------
        # AI FINANCIAL SCORE
        # ---------------------------------------

        score, risk = calculate_financial_score(
            salary,
            total_expenses,
            savings
        )

        # ---------------------------------------
        # ML RISK PREDICTION
        # ---------------------------------------

        ml_risk = predict_risk(
            salary,
            total_expenses,
            savings
        )

        # ---------------------------------------
        # PERSONALITY DETECTION
        # ---------------------------------------
        if salary > 0:
            personality = detect_personality(
            salary,
            savings
)
        else:
            personality = "Insufficient Data"    

        # ---------------------------------------
        # AI RECOMMENDATIONS
        # ---------------------------------------

        recommendations = generate_recommendations(
            score,
            ml_risk,
            savings
        )

        # ---------------------------------------
        # FUTURE SAVINGS PREDICTION
        # ---------------------------------------

        months, predictions = predict_future_savings(
            savings
        )

        # ---------------------------------------
        # DIGITAL TWIN SIMULATION
        # ---------------------------------------

        scenarios = financial_twin_simulation(
            salary,
            expenses
        )

        # ---------------------------------------
        # SAVE MEMORY
        # ---------------------------------------

        try:
            save_memory(
                user_input,
                f"Score: {score}, Risk: {risk}"
            )
        except:
            pass

        # ---------------------------------------
        # MAIN AI CARD
        # ---------------------------------------

        st.markdown(f"""
        <div class="ai-card">

        <h1>AI Executive Analysis</h1>

        <p><b>Salary:</b> ₹{salary:,.0f}</p>

        <p><b>Total Expenses:</b> ₹{total_expenses:,.0f}</p>

        <p><b>Savings:</b> ₹{savings:,.0f}</p>

        <p><b>Predicted Future Savings:</b>
        ₹{prediction['future_savings']:,.0f}</p>

        <p><b>Financial Score:</b> {score}/100</p>

        <p><b>Risk Level:</b> {risk}</p>

        <p><b>ML Risk Prediction:</b> {ml_risk}</p>

        <p><b>Financial Personality:</b> {personality}</p>

        </div>
        """, unsafe_allow_html=True)

        # ---------------------------------------
        # AI FINANCIAL TWIN
        # ---------------------------------------

        st.markdown(f"""
        <div class="ai-card">

        <h2>AI Financial Twin Simulation</h2>

        <h3>Job Loss Survival Analysis</h3>

        <p>
        AI predicts user can survive approximately
        <b>{scenarios['job_loss']['survival_months']} months</b>
        without income.
        </p>

        <h3>Inflation Impact Analysis</h3>

        <p>
        Projected monthly expense after inflation:
        <b>₹{scenarios['inflation']['new_expense']:,.0f}</b>
        </p>

        <p>
        Remaining estimated savings:
        <b>₹{scenarios['inflation']['remaining_savings']:,.0f}</b>
        </p>

        </div>
        """, unsafe_allow_html=True)

        # ---------------------------------------
        # EXPENSE PIE CHART
        # ---------------------------------------

        if expenses:

            categories = list(expenses.keys())
            amounts = list(expenses.values())

            expense_df = pd.DataFrame({
                "Category": categories,
                "Amount": amounts
            })

            pie_fig = px.pie(
                expense_df,
                names="Category",
                values="Amount",
                title="AI Expense Distribution"
            )

            st.plotly_chart(
                pie_fig,
                width="stretch"
            )

        # ---------------------------------------
        # AI SAVINGS FORECAST
        # ---------------------------------------

        forecast_df = pd.DataFrame({
            "Months": months,
            "Savings": predictions
        })

        forecast_fig = px.line(
            forecast_df,
            x="Months",
            y="Savings",
            title="AI Savings Forecast"
        )

        st.plotly_chart(
            forecast_fig,
            width="stretch"
        )            


        # ---------------------------------------


        # ---------------------------------------
        # AI RECOMMENDATIONS
        # ---------------------------------------

        st.subheader("AI Recommendations")

        dynamic_recommendations = []

        if savings < salary * 0.2:
            dynamic_recommendations.append(
                "AI detected low savings ratio. Reduce lifestyle expenses."
            )

        if total_expenses > salary * 0.7:
            dynamic_recommendations.append(
                "Expense ratio exceeds safe financial threshold."
            )

        if personality == "Aggressive Saver":
            dynamic_recommendations.append(
                "Excellent savings discipline detected."
            )

        if personality == "Debt Risk User":
            dynamic_recommendations.append(
                "AI recommends emergency fund stabilization."
            )

        # AI ENGINE RECOMMENDATIONS

        for rec in recommendations:
            dynamic_recommendations.append(rec)

        # REMOVE DUPLICATES

        dynamic_recommendations = list(
            set(dynamic_recommendations)
        )

        # DISPLAY

        for rec in dynamic_recommendations:

            st.markdown(f"""
            <div class="insight-card">
            ✅ {rec}
            </div>
            """, unsafe_allow_html=True)


        # ---------------------------------------
        # UNIFIED AI REPORT
        # ---------------------------------------

        report_data = {
            "Salary": salary,
            "Expenses": total_expenses,
            "Savings": savings,
            "Financial Score": score,
            "Risk": ml_risk,
            "Personality": personality,
            "Recommendations": dynamic_recommendations
        }

        report_path = generate_pdf_report(
            report_data
        )

        with open(report_path, "rb") as file:

            st.download_button(
                "Download AI Executive Report",
                file,
                file_name="NeuroCalcX_Report.pdf"
            )            

        # ---------------------------------------
  

        # ---------------------------------------
        # AI METRIC CARDS
        # ---------------------------------------

        col1, col2, col3 = st.columns(3)

        with col1:

            st.markdown("""
            <div class="metric-card">
            <h2>AI Reasoning</h2>
            <p>ACTIVE</p>
            </div>
            """, unsafe_allow_html=True)

        with col2:

            st.markdown("""
            <div class="metric-card">
            <h2>ML Fraud AI</h2>
            <p>RUNNING</p>
            </div>
            """, unsafe_allow_html=True)

        with col3:

            st.markdown("""
            <div class="metric-card">
            <h2>Forecast Engine</h2>
            <p>ONLINE</p>
            </div>
            """, unsafe_allow_html=True)

# ---------------------------------------
# FORECASTING PAGE
# ---------------------------------------

elif selected == "Forecasting":

    st.subheader("Financial Future Simulation")

    emi = st.number_input(
        "Current EMI",
        min_value=0
    )

    extra = st.number_input(
        "Extra Monthly Payment",
        min_value=0
    )

    if st.button("Simulate Future Savings"):

        simulation = emi_simulator(
            emi,
            extra
        )

        st.markdown(f"""
        <div class="ai-card">

        <h1>AI Simulation Result</h1>

        <p><b>Estimated Interest Reduction:</b>
        ₹{simulation['reduced_interest']:,.0f}</p>

        <p><b>Estimated Yearly Savings:</b>
        ₹{simulation['yearly_savings']:,.0f}</p>

        </div>
        """, unsafe_allow_html=True)

# ---------------------------------------
# ANALYTICS
# ---------------------------------------

elif selected == "Analytics":

    st.subheader("Advanced AI Analytics Dashboard")

    history = load_memory()

    if history:

        df = pd.DataFrame(history)

        st.dataframe(
            df,
            width="stretch"
        )

        usage_df = pd.DataFrame({
            "Usage": range(len(df))
        })

        fig = px.area(
            usage_df,
            y="Usage",
            title="AI System Growth"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    else:

        st.info("No analytics data available.")

    

# ---------------------------------------
# HISTORY
# ---------------------------------------

elif selected == "History":

    st.subheader("Conversation History")

    history = load_memory()

    if history:

        for item in reversed(history):

            st.write("User:")
            st.info(item["query"])

            st.write("AI:")
            st.success(item["result"])

            st.divider()

    else:

        st.info("No history available.")

# ---------------------------------------
# REPORTS
# ---------------------------------------

elif selected == "Reports":

    st.subheader("Generate AI Reports")

    st.subheader("AI Reports Center")

    st.info(
        "Generate reports directly from AI Assistant after analysis."
    )



# ---------------------------------------
# ABOUT PAGE
# ---------------------------------------

elif selected == "About":

    st.markdown("""

# NeuroCalc X

AI Cognitive Financial Intelligence Platform

## AIML Features

- NLP-based interaction
- Predictive financial forecasting
- AI recommendation engine
- Machine learning fraud detection
- Dynamic analytics
- Financial simulation engine
- Conversational memory
- AI-generated insights
- Interactive visualization
- AI Financial Twin
- ML Risk Analysis
- Behavioral Finance Intelligence
- Executive AI Reporting

## Built With

- Streamlit
- Python
- Plotly
- OpenAI
- Machine Learning
- NLP Engines
- Forecasting Systems

    """)