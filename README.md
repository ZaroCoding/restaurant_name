# Restaurant Name Generator

A small Streamlit app that uses LangChain and Groq to suggest a fancy restaurant name and menu items for a chosen cuisine.

## How it works

1. You pick a cuisine in the sidebar.
2. The first LLM call suggests a restaurant name for that cuisine.
3. The second LLM call suggests menu items for that restaurant name.

The chains are defined in `langchain_helper.py`, and the web page is in `main.py`.

## Setup

```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and put your Groq API key in it (get one at https://console.groq.com/keys):

```
GROQ_API_KEY=your_groq_api_key_here
```

## Run

```bash
streamlit run main.py
```
