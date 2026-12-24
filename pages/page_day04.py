import streamlit as st
from helpers.helpers_day04 import sum_instructions, instructions_in_long_barcode, day4_correct_file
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

st.image(ASSETS / "banner_day4.png", width="stretch")
st.markdown("In this puzzle, the user is given a list of partially 'broken' barcodes, such as 'rgrg????'. \nIn Part 1, the user has to minimize the number of instructions (i.e. characters in a repetitive color pattern, in this case 'rg') that is needed to fill out all barcodes in the list. \nIn Part 2, they have to do the same - but treat the file as one long barcode instead of multiple ones.")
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

    if day4_correct_file(data):

        if st.button("Calculate Solutions", type="primary"):
            with st.spinner("Calculating solutions..."):
                res = sum_instructions(data)
                res2 = instructions_in_long_barcode(data)

            st.write(
                "Sum of instructions needed when treating the file as multiple barcodes:"
            )
            st.metric("", res)

            st.write(
                "Sum of instructions needed when treating the file as one long barcode:"
            )
            st.metric("", res2)

    else:
        st.write(
            "Incorrect file for this puzzle."
        )


