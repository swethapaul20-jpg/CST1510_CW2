from groq import Groq
import streamlit as st

st.title("AI Query")

if "key" not in st.secrets or not st.secrets["key"]:
    st.error("Missing Groq API key in Streamlit secrets (`key`). Add it under App Settings -> Secrets.")
    st.stop()

client = Groq(
    api_key=st.secrets["key"],
)


def run_query(prompt_text):
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt_text,
            }
        ],
        model="openai/gpt-oss-120b",
    )
    st.markdown(chat_completion.choices[0].message.content)


txt = st.text_area("Text to AI")
call_query = st.button("Run Query")

if call_query:
    if txt.strip():
        run_query(txt)
    else:
        st.warning("Please enter some text first.")