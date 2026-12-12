import streamlit as st
from helpers.helpers_day01 import solve_multiplication

st.image("assets/banner_day1.png", width="stretch")

uploaded_file = st.file_uploader(

    "Upload your puzzle input", type=["txt"]
)

if uploaded_file is not None:
    data = uploaded_file.getvalue().decode("utf-8")

    if st.button("Calculate Solutions", type="primary"):
        with st.spinner("Calculating solutions..."):
            res = solve_multiplication(data, "most")
            res2 = solve_multiplication(data, "least")

        st.subheader("Part 1")
        st.write(
            "Multiplication of the 3 most common IDs in the file"
        )
        st.metric("Solution", res)

        st.subheader("Part 2")
        st.write(
            "Multiplication of the 3 least common IDs in the file"
        )
        st.metric("Solution", res2)




