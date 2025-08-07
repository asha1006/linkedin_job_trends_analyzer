# app.py
import streamlit as st
from data_loader import load_glassdoor_data, load_linkedin_data, load_revenue_data
from visualizer import (
    plot_job_count_by_sector,
    plot_jobs_by_company,
    plot_linkedin_job_distribution,
    plot_sector_vs_revenue
)

# Page config
st.set_page_config(page_title="LinkedIn Job Trends Analyzer", layout="wide")

# Title
st.title("📊 LinkedIn Job Trends Analyzer")

# Sidebar
st.sidebar.title("Navigation")
section = st.sidebar.radio("Go to", ["Overview", "Glassdoor Analysis", "LinkedIn Analysis", "Revenue Insights"])

# Load datasets
glassdoor_df = load_glassdoor_data()
linkedin_df = load_linkedin_data()
revenue_df = load_revenue_data()

# Overview Section
if section == "Overview":
    st.markdown("""
    ## 🔍 Project Overview

    This dashboard analyzes job trends in Data Science and Machine Learning using data from:
    - **Glassdoor**: Company-wise and sector-wise hiring
    - **LinkedIn**: Job availability by country
    - **Revenue Data**: Industry sector size and revenue
    
    📌 Useful for job seekers, analysts, and recruiters to understand which industries are hiring the most and where.
    """)

# Glassdoor Analysis
elif section == "Glassdoor Analysis":
    st.header("📈 Glassdoor Job Data Insights")

    st.subheader("Jobs by Sector")
    fig1 = plot_job_count_by_sector(glassdoor_df)
    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("Top Hiring Companies")
    fig2 = plot_jobs_by_company(glassdoor_df)
    st.plotly_chart(fig2, use_container_width=True)

# LinkedIn Job Analysis
elif section == "LinkedIn Analysis":
    st.header("🌍 LinkedIn Job Availability by Country")
    fig3 = plot_linkedin_job_distribution(linkedin_df)
    st.plotly_chart(fig3, use_container_width=True)

# Revenue vs Jobs Insights
elif section == "Revenue Insights":
    st.header("💰 Sector Revenue vs Job Count")
    fig4 = plot_sector_vs_revenue(revenue_df)
    st.plotly_chart(fig4, use_container_width=True)
