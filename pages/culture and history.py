import streamlit as st

st.title("Hidden Gems of Cirebon")
st.write("""
Beyond its famous food, Cirebon also has many beautiful places,
unique traditions, and cultural landmarks waiting to be explored.
""")
st.divider()
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap" rel="stylesheet">

<style>

.stApp {
    background-color: #fdf6ec;
}

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

h1 {
    color: #7f5539;
    text-align: center;
}

section[data-testid="stSidebar"] {
    background-color: #eed6c4;
}

.stChatMessage {
    border-radius: 15px;
    padding: 10px;
}

</style>
""", unsafe_allow_html=True)


st.header("Keraton Kasepuhan")

st.image(
    "https://upload.wikimedia.org/wikipedia/commons/1/16/Symbol_Keraton_Kasepuhan.jpg",
    use_container_width=True
)

with st.expander("Learn More"):
    st.write("""
    Keraton Kasepuhan is the oldest palace in Cirebon.
    
    The palace reflects a mix of:
    - Javanese culture
    - Islamic influence
    - Chinese architecture
    
    It is one of the most iconic historical sites in the city.
   
               https://share.google/QgeWx57TNLYp5xTLA
    """)




st.header("Batik Mega Mendung")

st.image(
    "https://almunawwirkomplekq.com/wp-content/uploads/2021/12/batik-mega.png",
    use_container_width=True
)

with st.expander("Why is it special?"):
    st.write("""
    Mega Mendung is a traditional batik motif from Cirebon.
    
    The cloud patterns symbolize:
    - calmness
    - patience
    - wisdom
    
    The design is strongly influenced by Chinese art and culture.

              https://share.google/8epPcAcQDAXjdqJP7
    """)




st.header("Sunyaragi Cave Park")

st.image(
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSlbQzcWUabAxG9pjpzYt8ytCwetEnIamX1Bg&s",
    use_container_width=True
)

with st.expander("Explore Sunyaragi"):
    st.write("""
    Sunyaragi Cave Park was once used by royal families
    for meditation and relaxation.
    
    The architecture combines:
    - natural stone structures
    - traditional Javanese style
    - spiritual atmosphere
   
              https://share.google/IXIpbBNl9v3TbWE3n
    """)



st.header("mask dance")
st.image(
    "https://img.merahputih.com/media/2015/10/01/FPwh8aWSf71443689289.jpg",
    use_container_width=True
)
with st.expander("Discover the Mask Dance"):
    st.write("""
    The mask dance is a traditional performance art in Cirebon.
    
    It combines:
    - dance
    - music
    - storytelling
    
    The dancers wear colorful masks that represent different characters and emotions.
    
              https://share.google/yjQ1bADPKMAylrW7j
    """)
st.success("Cirebon is more than just a culinary city ✨")