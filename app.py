import streamlit as st
from langchain_groq import ChatGroq
from langchain_classic.chains.summarize import load_summarize_chain
from langchain_classic.prompts import PromptTemplate
from langchain_community.document_loaders import YoutubeLoader, UnstructuredURLLoader
import validators


st.set_page_config(page_title="Text Summarizer")
st.title("Text Summarizer (YouTube + Website URLs)")

with st.sidebar:
    groq_api_key = st.text_input("Groq API Key", type="password")

url = st.text_input("Enter URL (YouTube video or website)")

llm = ChatGroq(model_name="llama-3.1-8b-instant", groq_api_key=groq_api_key)

prompt = PromptTemplate(
    template="Provide a summary of the following content in 300 words:\n\n{text}",
    input_variables=["text"]
)

if st.button("Summarize"):
    if not groq_api_key.strip():
        st.error("Please provide a Groq API key.")
    elif not url.strip() or not validators.url(url):
        st.error("Please enter a valid URL.")
    else:
        try:
            with st.spinner("Loading content and summarizing..."):
                # Load content
                if "youtube.com" in url or "youtu.be" in url:
                    loader = YoutubeLoader.from_youtube_url(url, add_video_info=False)
                else:
                    loader = UnstructuredURLLoader(urls=[url], ssl_verify=False, headers={
                            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
                            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
                            "Accept-Language": "en-US,en;q=0.5",
                            "Accept-Encoding": "gzip, deflate, br",
                            "Connection": "keep-alive",
                        })
                docs = loader.load()

                # Summarize
                chain = load_summarize_chain(llm, chain_type="stuff", prompt=prompt)
                result = chain.invoke(docs)

                st.success(result["output_text"])
        except Exception as e:
            st.error(f"Error: {e}")
