import streamlit as st

st.set_page_config(

    page_title = "Advent of Code 2026",
    layout = "wide"
)

pages = {

    "Overview": [

        st.Page("pages/home.py", title="Home", default=True)
    ],

    "Puzzle Solutions": [

        st.Page("pages/page_day01.py", title="Day 1"),
        st.Page("pages/page_day02.py", title="Day 2"),
        st.Page("pages/page_day03.py", title="Day 3"),
        st.Page("pages/page_day04.py", title="Day 4"),
        st.Page("pages/page_day05.py", title="Day 5")
    ],


}

navigation = st.navigation(pages)
navigation.run()