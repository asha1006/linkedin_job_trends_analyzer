import pandas as pd

def load_glassdoor_data():
    return pd.read_csv("data/2021-ds-ml-jobs-glassdoor.csv")

def load_linkedin_data():
    return pd.read_csv("data/2021-ds-ml-jobs-linkedin.csv")

def load_revenue_data():
    return pd.read_csv("data/2021-ds-sector-wise-revenues.csv")
