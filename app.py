import streamlit as st
import pandas as pd
from referee_engine import compare_cloud_options

st.set_page_config(page_title="The Referee", layout="centered")

st.title("⚖️ The Referee")
st.caption("A decision-support tool that explains trade-offs")

budget = st.selectbox("💰 Budget", ["Low", "Medium", "High"])
traffic = st.selectbox("📈 Expected Traffic", ["Low", "Medium", "High"])
team = st.selectbox("👥 Team Size", ["Small", "Medium", "Large"])
priority = st.selectbox("🎯 Priority", ["Cost", "Scalability", "Control"])

if st.button("🔍 Compare Options"):
    options, recommendation, reason = compare_cloud_options(
        budget, traffic, team, priority
    )

    st.subheader("📊 Comparison Table")
    df = pd.DataFrame(options)
    st.table(df)

    st.subheader("🏆 Referee’s Decision")
    st.success(recommendation)
    st.write(reason)
    st.subheader("⚖️ Trade-Off Explanation")
    st.info(
    "Choosing AWS Lambda means less control over infrastructure but zero scaling effort. "
    "Choosing EC2 gives you full control, but you must manage scaling and maintenance yourself. "
    "The best choice depends on whether you prioritize simplicity or control."
)


