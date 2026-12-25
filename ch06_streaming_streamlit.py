"""Chapter 06 (Optional UI): Real-Time Streaming with Streamlit.

Run with:
    streamlit run examples/ch06_streaming_streamlit.py
"""

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

st.title("OpenAI Streaming Demo")
prompt = st.text_input("Ask a question:")

if st.button("Generate") and prompt:
    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
        stream=True,
    )
    placeholder = st.empty()
    full_text = ""
    for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            full_text += delta
            placeholder.markdown(full_text + "▌")
    placeholder.markdown(full_text)
