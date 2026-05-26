import streamlit as st


st.set_page_config(
    page_title="Cirebon Uncovered",
    layout="wide"
)

st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&family=Playfair+Display:wght@700&display=swap" rel="stylesheet">

<style>

.stApp {
    background-color: #fdf6ec;
}

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

h1 {
    font-family: 'Playfair Display', serif;
    color: #7f5539;
    text-align: center;
    font-size: 55px !important;
}

h2, h3 {
    color: #9c6644;
}

section[data-testid="stSidebar"] {
    background-color: #eed6c4;
}

img {
    border-radius: 20px;
}

</style>
""", unsafe_allow_html=True)


st.title("Cirebon Uncovered: A cultural journey")

st.image(
    "https://www.google.com/url?sa=t&source=web&rct=j&url=https%3A%2F%2Fwww.batiqa.com%2Fid%2Fhotels%2Fcirebon%2Fread-article%2FSehari-di-Cirebon-Itinerary-Wisata-untuk-Traveler-On-Budget&ved=0CBYQjRxqFwoTCPCj-PnE1JQDFQAAAAAdAAAAABAh&opi=89978449",
    use_container_width=True
)

st.markdown("""
## Discover the Hidden Beauty of Cirebon

Cirebon is a city rich in:
- history
- culture
- traditional food
- unique traditions

This website will help you explore the hidden side of Cirebon.

Use the sidebar to navigate through pages.
""")

st.info("by Aisyah Putri")