import streamlit as st

st.image("assets/banner_home.png", width="stretch")

st.subheader("Welcome!")
st.markdown("This project contains my solutions to Day 1 - 5 of AdventOfCode2026.")
st.markdown("You can upload your puzzle input data for each day and see the result.")
st.markdown("Click on the buttons below to navigate to Days 1 - 5.")
st.subheader("Available Puzzles")

for day in range(1, 6):

    st.page_link(f"pages/page_day{day:02d}.py", label=f"Day {day} Puzzle Solution")
