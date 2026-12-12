import streamlit as st
from helpers.helpers_day05 import sum_of_reachable_numbers

st.image("assets/banner_day5.png", width="stretch")

uploaded_file = st.file_uploader(

    "Upload your puzzle input", type=["txt"]
)

if uploaded_file is not None:
    data = uploaded_file.getvalue().decode("utf-8")

    if st.button("Calculate Solutions", type="primary"):
        with st.spinner("Calculating solutions..."):
            res = sum_of_reachable_numbers(data, "3gen")
            res2 = sum_of_reachable_numbers(data, "4dig")

        st.subheader("Part 1")
        st.write(
            "Sum of reachable numbers that require at most 3 button presses"
        )
        st.metric("Solution", res)

        st.subheader("Part 2")
        st.write(
            "Sum of reachable numbers (by any number of button presses) with 4 digits or less"
        )
        st.metric("Solution", res2)




