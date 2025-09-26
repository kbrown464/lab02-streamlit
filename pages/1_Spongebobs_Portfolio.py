import streamlit as st

st.set_page_config(page_title="Spongebob's Portfolio", layout="centered")

st.title("Spongebob's Portfolio")
st.caption("A playful example page for Lab02.")

st.subheader("About")
st.write("Hi, I'm Spongebob! I make jellyfish art and work at the Krusty Krab.")

# Images must be referenced as if this file were in the project root:
# st.image("Images/profile_pic.png", caption="Portfolio Header")

st.subheader("Projects")
st.markdown(
    "- Jellyfish Gallery - Colorful photos and notes.\n"
    "- Bubble Art - Abstract bubble animations.\n"
    "- Krusty Krab Menu Revamp - UI mockups for an ordering page."
)
