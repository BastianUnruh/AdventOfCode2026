import streamlit as st
from helpers.helpers_day01 import solve_multiplication, day1_correct_file
import base64
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

with open(ASSETS / "wood.webp", "rb") as f:
    img = base64.b64encode(f.read()).decode()

st.markdown(f"""
<style>
.stApp {{
    background-image: url("data:image/webp;base64,{img}");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}}

.stMarkdown, .stText, .stHeading, .stPageLink, .stMetric {{
    background-color: #FFFDD0;
    color: black;
    padding: 10px;
    border-radius: 8px;
}}
</style>
""", unsafe_allow_html=True)

st.page_link("pages/home.py", label="← Back to Home")

st.image(ASSETS / "banner_day1.png", width="stretch")
st.markdown("In this puzzle, the user is given a list of IDs. \nIn Part 1, they have to multiply the 3 most common IDs in the list. \nIn Part 2, they have to multiply the 3 least common ones.")
st.markdown("Upload your puzzle input below.")

uploaded_file = st.file_uploader(

    "", type=["txt"]
)

if uploaded_file is not None:

    try:
        data = uploaded_file.getvalue().decode("utf-8-sig").strip()
    except UnicodeDecodeError:
        st.error("Please upload a UTF-8 encoded file.")
        st.stop()

    if day1_correct_file(data):

        if st.button("Calculate Solutions", type="primary"):
            with st.spinner("Calculating solutions..."):
                res = solve_multiplication(data, "most")
                res2 = solve_multiplication(data, "least")

            st.write(
                "When multiplying the 3 most common IDs in the file, the solution is:"
            )
            st.metric("", res)

            st.write(
                "When multiplying the 3 least common IDs in the file, the solution is:"
            )
            st.metric("", res2)

    else:
        st.write(
            "Incorrect file for this puzzle."
        )





