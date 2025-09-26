import streamlit as st

st.set_page_config(page_title="Web Development Lab02 - Home", layout="centered")

st.title("Web Development Lab02 - Home")
st.subheader("Khamari Brown - CS 1301")

st.markdown(
    "Welcome! Use the sidebar to navigate between pages.\n\n"
    "### Page Descriptions\n"
    "1. **Spongebob's Portfolio**: A fun mock portfolio page with images and sections.\n"
    "2. **Data About Me**: Quick facts about me shown as text and a small table."
)

# Optional header image
# st.image("Images/profile_pic.png", width=220)

st.info("The sidebar links appear automatically because pages live in the 'pages' folder.")
