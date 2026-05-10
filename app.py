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
# UI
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
# HERO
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

    user_input = st.text_input(
        "Ask NeuroCalc X",
        placeholder="Salary 50000 Rent 12000 Food 5000 Travel 3000"
    )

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

    if st.button("Analyze with NeuroCalc X"):

        intent = detect_intent(user_input)

        result = ""

        # ---------------------------------------
        # BUDGET AI
        # ---------------------------------------

        if intent == "budget":

            data = budget_planner(user_input)

            if data:

                forecast = financial_forecast(
                    data["savings"]
                )

                result = f"""
Financial Score: {data['score']}/100

Risk Level: {data['risk']}

Monthly Savings: ₹{data['savings']:,.0f}
"""

                st.markdown(f"""
                <div class="ai-card">
                <h1>AI Budget Analysis</h1>

                <p><b>Salary:</b> ₹{data['salary']:,.0f}</p>

                <p><b>Total Expenses:</b> ₹{data['total_expense']:,.0f}</p>

                <p><b>Savings:</b> ₹{data['savings']:,.0f}</p>

                <p><b>Financial Score:</b> {data['score']}/100</p>

                <p><b>Risk Level:</b> {data['risk']}</p>

                </div>
                """, unsafe_allow_html=True)

                # ---------------------------------------
                # PIE CHART
                # ---------------------------------------

                expense_df = pd.DataFrame({
                    "Category": [
                        "Rent",
                        "Food",
                        "Travel"
                    ][:len(data["expenses"])],

                    "Amount": data["expenses"]
                })

                pie_fig = px.pie(
                    expense_df,
                    names="Category",
                    values="Amount",
                    title="Expense Distribution"
                )

                st.plotly_chart(
                    pie_fig,
                    width="stretch"
                )

                # ---------------------------------------
                # FORECAST GRAPH
                # ---------------------------------------

                forecast_df = pd.DataFrame({
                    "Months": [
                        "3 Months",
                        "6 Months",
                        "12 Months"
                    ],

                    "Projected Savings": [
                        forecast["3_months"],
                        forecast["6_months"],
                        forecast["12_months"]
                    ]
                })

                line_fig = px.line(
                    forecast_df,
                    x="Months",
                    y="Projected Savings",
                    title="AI Savings Forecast"
                )

                st.plotly_chart(
                    line_fig,
                    width="stretch"
                )
                                # ---------------------------------------
                # RISK TIMELINE
                # ---------------------------------------

                risk_data = financial_risk_timeline(
                    data["savings"]
                )

                risk_df = pd.DataFrame(risk_data)

                risk_fig = px.area(
                    risk_df,
                    x="Month",
                    y="Projected Savings",
                    title="AI Financial Risk Timeline"
                )

                st.plotly_chart(
                    risk_fig,
                    width="stretch"
                )



                # ---------------------------------------
                # FORECAST INSIGHTS
                # ---------------------------------------

                st.subheader("AI Forecast Insights")

                for insight in forecast["insights"]:

                    st.markdown(f"""
                    <div class="insight-card">
                    {insight}
                    </div>
                    """, unsafe_allow_html=True)

                # ---------------------------------------
                # RECOMMENDATIONS
                # ---------------------------------------

                st.subheader("AI Recommendations")

                for rec in data["recommendations"]:

                    st.markdown(f"""
                    <div class="insight-card">
                    {rec}
                    </div>
                    """, unsafe_allow_html=True)

        # ---------------------------------------
        # GENERAL AI
        # ---------------------------------------

        else:

            with open("prompt.txt", "r", encoding="utf-8") as file:
                system_prompt = file.read()

            response = client.chat.completions.create(
                model="mistralai/mistral-7b-instruct:free",
                messages=[
                    {
                        "role": "system",
                        "content": system_prompt
                    },
                    {
                        "role": "user",
                        "content": user_input
                    }
                ]
            )

            result = response.choices[0].message.content

            st.markdown(f"""
            <div class="ai-card">
            <h1>AI Response</h1>
            <p>{result}</p>
            </div>
            """, unsafe_allow_html=True)

        # ---------------------------------------
        # FRAUD DETECTION
        # ---------------------------------------

        fraud = detect_fraud(user_input)

        if fraud:
            st.error(fraud)

        # ---------------------------------------
        # AI INSIGHTS
        # ---------------------------------------

        insights = generate_ai_insights(
            user_input,
            result
        )

        st.subheader("AI Insights")

        for insight in insights:

            st.markdown(f"""
            <div class="insight-card">
            {insight}
            </div>
            """, unsafe_allow_html=True)

        # ---------------------------------------
        # SAVE MEMORY
        # ---------------------------------------

        save_memory(user_input, result)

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

# ---------------------------------------
# REPORTS
# ---------------------------------------

elif selected == "Reports":

    st.subheader("Generate AI Reports")

    history = load_memory()

    if history:

        latest = history[-1]

        if st.button("Generate PDF Report"):

            pdf_path = generate_pdf(
                latest["query"],
                latest["result"]
            )

            with open(pdf_path, "rb") as file:

                st.download_button(
                    label="Download AI Report",
                    data=file,
                    file_name="NeuroCalcX_Report.pdf",
                    mime="application/pdf"
                )

# ---------------------------------------
# ABOUT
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

    """)