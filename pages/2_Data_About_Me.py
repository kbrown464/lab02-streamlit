import streamlit as st
import pandas as pd

st.set_page_config(page_title="Data About Me", layout="centered")

st.title("Data About Me")

st.write("Quick facts presented as a tiny table:")

data = {
    "Field": ["Name", "School", "Major", "Interests"],
    "Value": ["Khamari Brown", "Georgia Tech", "Mathematics", "Trading, coding, fishing"]
}
df = pd.DataFrame(data)
st.dataframe(df, use_container_width=True)

st.subheader("Short Bio")
st.write(
    "I'm a GT student exploring web development and Python. "
    "This page shows how to render data and text together."
)

# Example image usage
# st.image("Images/profile_pic.png", caption="Me (placeholder)")
