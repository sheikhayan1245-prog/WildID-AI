import streamlit as st

st.set_page_config(
    page_title="WildID-AI",
    page_icon="🐅",
    layout="wide",
)

st.title("🐅 WildID-AI")
st.subheader("Tiger Re-identification & Early-Warning System")

st.info("Prototype dashboard — Demo Mode")

col1, col2, col3 = st.columns(3)

col1.metric("Tiger Sightings", 0)
col2.metric("Active Alerts", 0)
col3.metric("Known Tigers", 0)

st.write("Welcome to the WildID-AI monitoring dashboard.")
st.caption("Tadoba wildlife scenario | Demo data only")