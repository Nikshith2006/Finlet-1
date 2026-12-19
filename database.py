import streamlit as st
import gspread
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

DEFAULT_SHEET_ID = "1fqKcxY1PHypSJ1AVOMKfCG_mhcbH01D9y4JcNL4yH7k"


@st.cache_resource
def get_worksheets():
    try:
        creds = Credentials.from_service_account_info(
            st.secrets["gcp_service_account"],
            scopes=SCOPES
        )
        client = gspread.authorize(creds)

        sheet_id = st.secrets.get("SPREADSHEET_ID", DEFAULT_SHEET_ID)
        spreadsheet = client.open_by_key(sheet_id)

        expenses_ws = spreadsheet.worksheet("expenses")
        users_ws = spreadsheet.worksheet("users")
        return expenses_ws, users_ws
    except Exception as e:
        st.error(f"Database connection error: {e}")
        st.stop()


expenses_sheet, users_sheet = get_worksheets()
