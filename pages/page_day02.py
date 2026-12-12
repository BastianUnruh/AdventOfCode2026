import streamlit as st
from helpers.helpers_day02 import path_distance

st.image("assets/banner_day2.png", width="stretch")

uploaded_file = st.file_uploader(

    "Upload your puzzle input", type=["txt"]
)

if uploaded_file is not None:
    data = uploaded_file.getvalue().decode("utf-8")

    if st.button("Calculate Solutions", type="primary"):
        with st.spinner("Calculating solutions..."):
            res = path_distance(data, "default")
            res2 = path_distance(data, "rearrange")

        st.subheader("Part 1")
        st.write(
            "Total Path Distance"
        )
        st.metric("Solution", res)

        st.subheader("Part 2")
        st.write(
            "Total Path Distance with Rearranged Path"
        )
        st.metric("Solution", res2)




