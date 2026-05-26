import streamlit as st
from google import genai


st.set_page_config(
    page_title="Cirebon Chatbot",
    page_icon="🌊",
    layout="wide"
)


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


st.title("🌊 Cirebon AI Chatbot")

st.write("""
Ask anything about:
- culture
- history
- culinary
- tourism
of Cirebon!
""")


API_KEY = st.secrets["GEMINI_API_KEY"]

client = genai.Client(api_key=API_KEY)


data_cirebon = """
Cirebon is a city located in West Java, Indonesia.

Famous things about Cirebon:
- Keraton Kasepuhan
- Batik Mega Mendung
- Empal Gentong
- Nasi Jamblang
- Sunyaragi Cave Park

Cirebon culture is influenced by:
- Javanese culture
- Sundanese culture
- Chinese culture
- Arabic culture
"""


instruksi_sistem = f"""
You are a friendly AI assistant for a website called Cirebon Uncovered.

Answer questions ONLY based on this information:

{data_cirebon}

If the question is outside the information above,
say politely that you do not know.
"""


if "riwayat_chat" not in st.session_state:
    st.session_state.riwayat_chat = [
        {
            "role": "assistant",
            "teks": "Hello! Ask me anything about Cirebon ✨"
        }
    ]


for pesan in st.session_state.riwayat_chat:

    with st.chat_message(pesan["role"]):
        st.markdown(pesan["teks"])


pertanyaan = st.chat_input("Ask something about Cirebon...")

if pertanyaan:

    # USER MESSAGE
    with st.chat_message("user"):
        st.markdown(pertanyaan)

    st.session_state.riwayat_chat.append(
        {
            "role": "user",
            "teks": pertanyaan
        }
    )

    
    konteks_obrolan = instruksi_sistem + "\n\nConversation:\n"

    for msg in st.session_state.riwayat_chat:
        konteks_obrolan += f"{msg['role']}: {msg['teks']}\n"

    
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                response = client.models.generate_content(
                    model="gemini-2.5-flash-lite",
                    contents=konteks_obrolan
                )

                jawaban = response.text

            except Exception as e:

                jawaban = f"Error: {e}"

            st.markdown(jawaban)

    
    st.session_state.riwayat_chat.append(
        {
            "role": "assistant",
            "teks": jawaban
        }
    )