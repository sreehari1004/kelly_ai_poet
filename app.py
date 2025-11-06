import streamlit as st
from groq import Groq
from prompts import kelly_prompt

# --- Streamlit page setup ---
st.set_page_config(page_title="Kelly — The AI Skeptical Poet", page_icon="🤖")

st.title("🤖 Kelly — The AI Skeptical Poet")
st.markdown(
    "Ask Kelly a question about AI — she'll answer as a skeptical scientist in verse, "
    "balancing logic with lyric."
)

# --- Initialize Groq client ---
client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# --- User Input ---
user_input = st.text_input("Ask Kelly something about AI:")

# --- Response Generation ---
if user_input:
    with st.spinner("Kelly is composing her thoughts..."):
        response = client.chat.completions.create(
            model="llama3-8b-8192",  # or another Groq-supported model
            messages=[
                {"role": "system", "content": kelly_prompt},
                {"role": "user", "content": user_input},
            ],
        )
        reply = response.choices[0].message.content.strip()

    st.subheader("💭 Kelly’s Poetic Reply:")
    st.write(reply)
    st.divider()
    st.caption("Powered by Groq • Crafted by Buddy for Generative AI class ✨")
