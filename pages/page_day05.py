import streamlit as st
from helpers.helpers_day05 import sum_of_reachable_numbers, day5_correct_file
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

st.image(ASSETS / "banner_day5.png", width="stretch")
st.markdown("In this puzzle, the user is given a list of microwave buttons, such as [*A], which multiplies the current number by A. \nIn Part 1, the user has to calculate the sum of all numbers that are reachable with at most 3 button presses. \nIn Part 2, they have to calculate the sum of numbers reachable by any number of button presses - but below 5 digits in length.")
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

    if day5_correct_file(data):

        if st.button("Calculate Solutions", type="primary"):
            with st.spinner("Calculating solutions..."):
                res = sum_of_reachable_numbers(data, "3gen")
                res2 = sum_of_reachable_numbers(data, "4dig")

            st.write(
                "Sum of reachable numbers that require at most 3 button presses:"
            )
            st.metric("", res)

            st.write(
                "Sum of reachable numbers (by any number of button presses) with 4 digits or less:"
            )
            st.metric("", res2)

    else:
        st.write(
            "Incorrect file for this puzzle."
        )


