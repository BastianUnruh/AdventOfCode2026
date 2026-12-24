import streamlit as st
from helpers.helpers_day03 import square_count, count_all_squares, day3_correct_file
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

st.image(ASSETS / "banner_day3.png", width="stretch")
st.markdown("In this puzzle, the user is given a grid, where '#' marks the position of a tree, and '.' marks positions without trees. \nIn Part 1, the user has to calculate the total number of squares with trees at all 4 corners. \nIn Part 2, they have to also account for rotated squares.")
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

    if day3_correct_file(data):

        if st.button("Calculate Solutions", type="primary"):
            with st.spinner("Calculating solutions..."):
                res = square_count(data)
                res2 = count_all_squares(data)

            st.write(
                "Number of (non-rotated) squares on the grid:"
            )
            st.metric("", res)

            st.write(
                "Number of squares (including rotated ones) on the grid:"
            )
            st.metric("", res2)

    else:
        st.write(
            "Incorrect file for this puzzle."
        )


