import streamlit as st
from ml.predict import predict_grade
from crud import calculate_percentage
import plotly.graph_objects as go

st.set_page_config(
    page_title="AI Prediction",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Student Performance Prediction")
st.markdown("---")
col1, col2 = st.columns(2)
with col1:
    mathematics = st.slider("Mathematics",0,100,70)
    science = st.slider("Science",0,100,70)
    social_science = st.slider("Social Science",0,100,70)

with col2:
    computer = st.slider("Computer",0,100,70)
    english = st.slider("English",0,100,70)
st.markdown("---")

if st.button("🎯 Predict Performance"):
    percentage = calculate_percentage(
        mathematics,
        science,
        social_science,
        computer,
        english
    )

    grade = predict_grade(
        mathematics,
        science,
        social_science,
        computer,
        english
    )

    st.success(f"🎓 Predicted Grade : {grade}")

    with col1:

        st.metric(
            "Overall Percentage",
            f"{percentage}%"
        )

    with col2:

        st.metric(
            "Predicted Grade",
            grade
        )

    # Performance Meter

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=percentage,
            title={"text":"Performance Score"},
            gauge={
                "axis":{"range":[0,100]},
                "bar":{"color":"green"},
                "steps":[
                    {"range":[0,40],"color":"red"},
                    {"range":[40,60],"color":"orange"},
                    {"range":[60,80],"color":"yellow"},
                    {"range":[80,100],"color":"lightgreen"}
                ]
            }
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("🤖 AI Study Recommendations")
    recommendations = []
    subjects = {
    "Mathematics": mathematics,
    "Science": science,
    "Social Science": social_science,
    "Computer": computer,
    "English": english
    }

    for subject, marks in subjects.items():
        if marks < 50:
            recommendations.append(
            f"🔴 Focus more on {subject}. Practice daily."
            )
        elif marks < 70:
            recommendations.append(
            f"🟡 Improve {subject} by solving more questions."
            )
        else:
            recommendations.append(
            f"🟢 Excellent performance in {subject}."
            )

    for recommendation in recommendations:
        st.write(recommendation)
    st.markdown("---")
    st.subheader("📊 Performance Summary")
    if percentage >= 90:
        st.success(
        "Outstanding performance! Keep it up! 🌟"
        )
    elif percentage >= 80:
        st.success(
        "Very good performance. You are on the right track."
        )

    elif percentage >= 70:
        st.info(
        "Good performance. A little more practice can improve your grade."
        )

    elif percentage >= 60:
        st.warning(
        "Average performance. Spend more time on weak subjects."
        )

    else:
        st.error(
        "Performance needs improvement. Make a study timetable and revise regularly."
        )