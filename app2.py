import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns 
import streamlit as st
from pathlib import Path

data_path = Path(__file__).with_name("bank.csv")
if data_path.exists():
    df = pd.read_csv(data_path)
else:
    uploaded = st.file_uploader("Upload bank.csv", type=["csv"])
    if uploaded is not None:
        df = pd.read_csv(uploaded)
    else:
        st.error(f"bank.csv not found at {data_path}. Upload a CSV to continue or place bank.csv next to this script.")
        st.stop()

st.set_page_config(page_title="Real time Analysis Dashboard ",page_icon="✅",layout="wide")
st.title('Real time Analysis Dashboard')

job_filter=st.selectbox('select a job',pd.unique(df['job']))
df= df[df['job']==job_filter]

avg_age=np.mean(df['age'])
count_married= int(df[(df['marital']=='married')]['marital'].count())
balance = np.mean(df['balance'])

kpi1,kpi2,kpi3=st.columns(3)
kpi1.metric(label='Age⏳',value=round(avg_age),delta=round(avg_age))
kpi2.metric(label='Married count💍', value=int(count_married),delta=round(count_married))
kpi3.metric(label='balance＄',value=f'＄{round(balance,2)}',delta=round(balance/count_married)*100)

col1,col2=st.columns(2)
with col1:
    fig1=plt.figure(figsize=(9,9))
    sns.barplot(data=df,y='Age',x='Marital',palette='muted')
    st.pyplot(fig1)
with col2:
    fig2=plt.figure(figsize=(9,9))
    sns.histplot(data=df,x='Age')
    st.pyplot(fig2)
