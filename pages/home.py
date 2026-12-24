import streamlit as st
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

.stMarkdown, .stText, .stHeading, .stPageLink {{
    background-color: #FFFDD0;
    color: black;
    padding: 10px;
    border-radius: 8px;
}}
</style>
""", unsafe_allow_html=True)

st.image(ASSETS / "banner_home.png", width="stretch")

st.subheader("About this Project")
st.markdown("AdventOfCode is a popular coding advent calendar. \nIts 12 puzzles consist of 2 parts each, and get increasingly harder as the days progress. \nThis project contains my solutions to Day 1 - 5.")
st.markdown("On each day's page, you will see an option to upload your puzzle input. \nYou can get it on adventofcode.com by logging in, copying your puzzle input data, and saving it in a .txt file. \nAfter uploading it on this site's corresponding page, the correct solution will be displayed to you.")
st.markdown("Click on the buttons below to navigate to Days 1 - 5.")
st.subheader("Puzzle Input Pages")

for day in range(1, 6):

    st.page_link(f"pages/page_day{day:02d}.py", label=f"Day {day}")
