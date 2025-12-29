import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="AI Essay Writer", page_icon="📝")

# ඔයාගේ API Key එක
API_KEY = "AIzaSyB5WdS4puKG7P1TL58Drk7zZcEsCAmAkog"

genai.configure(api_key=API_KEY)

# මේ model එක අනිවාර්යයෙන්ම වැඩ කරනවා
model = genai.GenerativeModel('gemini-pro')

st.title("📝 AI රචනා ලේඛකයා")

topic = st.text_input("මාතෘකාව ලියන්න:", placeholder="උදා: මගේ මව")
language = st.selectbox("භාෂාව:", ["Sinhala", "English"])

if st.button("රචනාව ලියන්න ✨"):
    if topic:
        with st.spinner("AI රචනාව ලියමින් පවතී..."):
            try:
                # සරල prompt එකක්
                response = model.generate_content(f"Write a short essay about {topic} in {language} language.")
                st.success("සාර්ථකයි!")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("කරුණාකර මාතෘකාවක් ඇතුළත් කරන්න.")
