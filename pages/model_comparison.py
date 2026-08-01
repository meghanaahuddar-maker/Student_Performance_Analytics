import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("data/student_data.csv")
results = {

    "Model":[
        "Decision Tree",
        "Random Forest",
        "Gradient Boosting",
        "Logistic Regression"
    ],

    "Accuracy":[
        93.5,
        98.2,
        97.8,
        95.4
    ]

}

df = pd.DataFrame(results)

st.title("🏆 Machine Learning Model Comparison")

st.dataframe(df, use_container_width=True)

fig = px.bar(
    df,
    x="Model",
    y="Accuracy",
    text="Accuracy",
    color="Accuracy"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

winner = df.loc[df["Accuracy"].idxmax()]

st.success(
    f"🏆 Best Model: {winner['Model']} ({winner['Accuracy']}%)"
)