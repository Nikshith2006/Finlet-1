import os
import streamlit as st
from dotenv import load_dotenv
from streamlit_oauth import OAuth2Component

load_dotenv()

# Load Gemini API key(s) safely from Streamlit Secrets or .env
GOOGLE_API_KEYS = []

if "GOOGLE_API_KEYS" in st.secrets:
    raw = st.secrets["GOOGLE_API_KEYS"]
    GOOGLE_API_KEYS = list(raw) if isinstance(raw, (list, tuple)) else [raw]
elif "GEMINI_API_KEY" in st.secrets:
    GOOGLE_API_KEYS = [st.secrets["GEMINI_API_KEY"]]
elif "GOOGLE_API_KEY" in st.secrets:
    GOOGLE_API_KEYS = [st.secrets["GOOGLE_API_KEY"]]
else:
    env_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if env_key:
        GOOGLE_API_KEYS = [env_key]

# Load Google OAuth credentials from Streamlit Secrets or .env
GOOGLE_CLIENT_ID = st.secrets.get("GOOGLE_CLIENT_ID", os.getenv("GOOGLE_CLIENT_ID"))
GOOGLE_CLIENT_SECRET = st.secrets.get("GOOGLE_CLIENT_SECRET", os.getenv("GOOGLE_CLIENT_SECRET"))

AUTHORIZE_URL = "https://accounts.google.com/o/oauth2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"

oauth2 = OAuth2Component(
    GOOGLE_CLIENT_ID,
    GOOGLE_CLIENT_SECRET,
    AUTHORIZE_URL,
    TOKEN_URL,
    TOKEN_URL
)
