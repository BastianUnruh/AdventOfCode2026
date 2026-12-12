import streamlit as st
from helpers.helpers_day03 import square_count, count_all_squares

st.image("assets/banner_day3.png", width="stretch")

uploaded_file = st.file_uploader(

    "Upload your puzzle input", type=["txt"]
)

if uploaded_file is not None:
    data = uploaded_file.getvalue().decode("utf-8")

    if st.button("Calculate Solutions", type="primary"):
        with st.spinner("Calculating solutions..."):
            res = square_count(data)
            res2 = count_all_squares(data)

        st.subheader("Part 1")
        st.write(
            "Counting all non-rotated squares on the grid"
        )
        st.metric("Solution", res)

        st.subheader("Part 2")
        st.write(
            "Counting all squares (including rotated ones) on the grid"
        )
        st.metric("Solution", res2)




