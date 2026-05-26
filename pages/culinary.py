import streamlit as st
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

st.title("Traditional Culinary of Cirebon")
st.write("""
         Cirebon is famous for its delicious traditional foods with rich flavors and unique cooking traditions.
Click each food to learn more about its description and recommended places.
         """)
st.divider()


makanan = {
    "Empal Gentong": {
        "gambar": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSTwuXEoP6ww6_mBkLQMUAHpJoLMtVS2jaLDw&s",
        "deskripsi": "Traditional beef curry from Cirebon cooked in a clay pot with rich coconut milk broth.",
        "tempat": "Empal Gentong H. Apud(https://share.google/kbvi7kjYgVNh5OntO)"
    },

    "Nasi Jamblang": {
        "gambar": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTVTMFV-oufbpb49tbydIZA4t8FgxceWV5l_Q&s",
        "deskripsi": "Rice wrapped in teak leaves served with many side dishes.",
        "tempat": "Nasi Jamblang pelabuhan(https://share.google/jdknDW5pU4Dok3Lnk)"
    },

    "Tahu Gejrot": {
        "gambar": "https://hypeabis.id/assets/content/202408291436221724916982_crop.jpg",
        "deskripsi": "Fried tofu served with sweet, spicy, and sour sauce.",
        "tempat": "Tahu Gejrot Kanoman(https://share.google/7Bl7Qtm5pka33XX0n)"
    },

    "Docang": {
        "gambar": "https://indonesiakaya.com/wp-content/uploads/2022/04/cla09495-scaled.jpg",
        "deskripsi": "Traditional soup with lontong, cassava leaves, bean sprouts, and crackers.",
        "tempat": "Docang Pak Kumis(https://share.google/85Rg7ao9nuNQmM8jC)"
    },

    "Nasi Lengko": {
        "gambar": "https://i.ytimg.com/vi/dtmkeWEbkZY/maxresdefault.jpg",
        "deskripsi": "Healthy rice dish with tofu, tempeh, bean sprouts, cucumber, and peanut sauce.",
        "tempat": "Nasi Lengko H. Barno(https://share.google/MqZTWpuOEfvHICF9z)"
    }
}


for nama, info in makanan.items():

    st.subheader(nama)

    
    st.image(info["gambar"], width=350)

    if st.button(f"See Details - {nama}"):

        st.write("📖 Description:")
        st.write(info["deskripsi"])

        st.write("📍 Recommended Place:")
        st.success(info["tempat"])

    