import streamlit as st
from helpers.helpers_day04 import sum_instructions, instructions_in_long_barcode

st.image("assets/banner_day4.png", width="stretch")

uploaded_file = st.file_uploader(

    "Upload your puzzle input", type=["txt"]
)

if uploaded_file is not None:
    data = uploaded_file.getvalue().decode("utf-8")

    if st.button("Calculate Solutions", type="primary"):
        with st.spinner("Calculating solutions..."):
            res = sum_instructions(data)
            res2 = instructions_in_long_barcode(data)

        st.subheader("Part 1")
        st.write(
            "Sum of instructions needed when treating the file as multiple barcodes"
        )
        st.metric("Solution", res)

        st.subheader("Part 2")
        st.write(
            "Sum of instructions needed when treating the file as one long barcode"
        )
        st.metric("Solution", res2)




