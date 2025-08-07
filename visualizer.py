# visualizer.py
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

def plot_job_count_by_sector(glassdoor_df):
    sector_counts = glassdoor_df['sector_name'].value_counts().reset_index()
    sector_counts.columns = ['Sector', 'Job Count']
    fig = px.bar(sector_counts, x='Sector', y='Job Count', title="Job Count by Sector (Glassdoor)", text='Job Count')
    fig.update_layout(xaxis_tickangle=-45)
    return fig

def plot_jobs_by_company(glassdoor_df):
    company_counts = glassdoor_df['company'].value_counts().head(10).reset_index()
    company_counts.columns = ['Company', 'Job Count']
    fig = px.bar(company_counts, x='Company', y='Job Count', title='Top 10 Hiring Companies on Glassdoor')
    return fig

def plot_linkedin_job_distribution(linkedin_df):
    fig = px.pie(linkedin_df, values='LinkedIn_DS_Jobs_Count', names='Country', title='LinkedIn Job Distribution by Country')
    return fig

def plot_sector_vs_revenue(revenue_df):
    fig = px.scatter(revenue_df, x='RevenueRank', y='Revenue', size='conter', color='Sector',
                     hover_name='Sector', log_y=True,
                     title='Sector Revenue vs Rank (Size = Job Count)')
    return fig
