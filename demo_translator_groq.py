
import streamlit as st 
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()


model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)


def Translator_text(text,language):
    prompt = ChatPromptTemplate.from_messages([
      ("system", f"""You are a professional translator. Your task is to accurately translate the given English text into {language}.
        - Preserve the original meaning, tone, and context. 
        - Provide a natural, fluent translation.
        Avoid unnecessary explanations or additional text—return only the translated sentence."""), 
        ("human", "{text}")
    ])

    chain = prompt | model | StrOutputParser()
    return chain.invoke({"text":text})

st.title("GenAI Translator")

languages = [
    "Hindi", "Tamil", "Malayalam", "French", "Spanish", "German", "Chinese", "Japanese", "Arabic", "Portuguese","Marathi"
]
selected_languages = st.multiselect("Select languages to translate into:", languages, default=["Hindi", "Tamil", "Malayalam"])
user_input = st.text_area("Enter text to translate")

if st.button("Translate"):
  if user_input.strip():
    with st.spinner("Translating..."):
      translations = {lang: Translator_text(user_input, lang) for lang in selected_languages}
      # st.write(selected_languages)
      # st.write(translations)
    st.subheader("Translations:")
    for lang, translation in translations.items():
       st.write(f"**{lang}:** {translation}")
  else:
      st.warning("Please enter some text")
