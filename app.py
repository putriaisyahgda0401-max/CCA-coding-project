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
st.write("""
         This website introduces the beauty of Cirebon through its traditional culinary, history, and culture. 
You can explore famous local foods, discover cultural heritage such as Tari Topeng Cirebon, 
and learn more about one of Indonesia’s unique historical cities.
         """)
st.divider() 

st.image(
    "https://asset.kompas.com/crops/vwRe-ykUirETC5jZ-LWYBVWkdQc=/0x0:780x390/1200x800/data/photo/2019/06/27/4017825483.jpg",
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

st.info("Enjoy your journey through the rich traditions of Cirebon!")