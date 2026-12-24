import streamlit as st
from helpers.helpers_day02 import path_distance, day2_correct_file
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

st.image(ASSETS / "banner_day2.png", width="stretch")
st.markdown("In this puzzle, the user is given a path consisting of a sequence of 6 different colors (roygbv). \nThe distance between r and o is 1, the distance between r and r is 6, and so on. \nIn Part 1, the user has to calculate the total distance of the given path. \nIn Part 2, they have to rearrange it to maximize its path length, and then calculate that length.")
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

    if day2_correct_file(data):

        if st.button("Calculate Solutions", type="primary"):
            with st.spinner("Calculating solutions..."):
                res = path_distance(data, "default")
                res2 = path_distance(data, "rearrange")

            st.write(
                "Total Path Distance: "
            )
            st.metric("", res)

            st.write(
                "Total Path Distance with Rearranged Path:"
            )
            st.metric("", res2)

    else:
        st.write(
            "Incorrect file for this puzzle."
        )



