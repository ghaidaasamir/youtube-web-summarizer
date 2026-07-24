# YouTube / website summarizer

Paste a URL — a YouTube video or any web page — and get a ~300 word summary back.
For YouTube it pulls the transcript; for regular pages it scrapes the text. The
summary is done with a LangChain "stuff" chain running on Groq.

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

Enter your Groq API key in the sidebar, paste a URL, and hit Summarize.

Note: very long videos or pages can overflow the model's context — the "stuff"
strategy sends everything in one prompt, which keeps things simple but has limits.
