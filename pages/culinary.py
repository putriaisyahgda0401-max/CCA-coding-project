import streamlit as st

st.title("Traditional Culinary of Cirebon")


makanan = {
    "Empal Gentong": {
        "gambar": "https://www.google.com/url?sa=t&source=web&rct=j&url=https%3A%2F%2Fwww.orami.co.id%2Ftools%2Fresep%2Fresep-empal-gentong&ved=0CBYQjRxqFwoTCPCwyJ3P1pQDFQAAAAAdAAAAABAG&opi=89978449",
        "deskripsi": "Traditional beef curry from Cirebon cooked in a clay pot with rich coconut milk broth.",
        "tempat": "Empal Gentong H. Apud(https://share.google/kbvi7kjYgVNh5OntO)"
    },

    "Nasi Jamblang": {
        "gambar": "https://www.google.com/url?sa=t&source=web&rct=j&url=https%3A%2F%2Fwiratech.co.id%2Fnasi-jamblang%2F&ved=0CBYQjRxqFwoTCMCEqa7P1pQDFQAAAAAdAAAAABAG&opi=89978449",
        "deskripsi": "Rice wrapped in teak leaves served with many side dishes.",
        "tempat": "Nasi Jamblang pelabuhan(https://share.google/jdknDW5pU4Dok3Lnk)"
    },

    "Tahu Gejrot": {
        "gambar": "https://www.google.com/url?sa=t&source=web&rct=j&url=https%3A%2F%2Fwww.tokopedia.com%2Fblog%2Fresep-cara-membuat-tahu-gejrot-hlv%2F%3Futm_source%3Dgoogle%26utm_medium%3Dorganic&ved=0CBYQjRxqFwoTCKCfyLnP1pQDFQAAAAAdAAAAABAG&opi=89978449",
        "deskripsi": "Fried tofu served with sweet, spicy, and sour sauce.",
        "tempat": "Tahu Gejrot Kanoman(https://share.google/7Bl7Qtm5pka33XX0n)"
    },

    "Docang": {
        "gambar": "https://www.google.com/url?sa=t&source=web&rct=j&url=https%3A%2F%2Fwww.merahputih.com%2Fpost%2Fread%2Fdocang-makanan-kesukaan-wali-songo-yang-cocok-disajikan-pagi-hari&ved=0CBYQjRxqFwoTCPCM2cXP1pQDFQAAAAAdAAAAABAG&opi=89978449",
        "deskripsi": "Traditional soup with lontong, cassava leaves, bean sprouts, and crackers.",
        "tempat": "Docang Pak Kumis(https://share.google/85Rg7ao9nuNQmM8jC)"
    },

    "Nasi Lengko": {
        "gambar": "https://www.google.com/url?sa=t&source=web&rct=j&url=https%3A%2F%2Fwww.yummy.co.id%2Fresep%2Fnasi-lengko-cirebon-2&ved=0CBYQjRxqFwoTCNDhl9zP1pQDFQAAAAAdAAAAABAi&opi=89978449",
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

    