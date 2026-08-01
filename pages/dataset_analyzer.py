import streamlit as st
import pandas as pd
st.title("📊 Dataset Analyzer")
file = st.file_uploader("Upload CSV", type="csv")
if file:
    df = pd.read_csv(file)
    st.subheader("Dataset")
    st.dataframe(df)
    st.subheader("Shape")
    st.write(df.shape)
    st.subheader("Columns")
    st.write(df.columns)
    st.subheader("Statistics")
    st.write(df.describe())

    import plotly.express as px
    column = st.selectbox(
    "Choose Column",
     df.columns
    )
    fig = px.histogram(
    df,
    x=column
    )
    st.plotly_chart(fig)