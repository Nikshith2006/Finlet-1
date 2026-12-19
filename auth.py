import streamlit as st
import pandas as pd
import os
import requests
from dotenv import load_dotenv
from streamlit_oauth import OAuth2Component

from database import users_sheet

load_dotenv()

# Read from Streamlit Secrets on Cloud, fallback to .env locally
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


def _get_users_df():
    records = users_sheet.get_all_records()
    if not records:
        return pd.DataFrame(columns=["Name", "Contact", "MonthlyIncome", "MonthlyBudget"])
    return pd.DataFrame(records)


def login():

    st.markdown(
        """
        <h1 style='text-align:center;'>🔐 Finlet</h1>
        <p style='text-align:center;color:gray;font-size:18px;'>
        Smart Budget Monitoring System
        </p>
        """,
        unsafe_allow_html=True
    )

    users = _get_users_df()

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        name = st.text_input("👤 Name")
        contact = st.text_input("📧 Email or Phone")

        if st.button("Login", use_container_width=True):
            clean_name = name.strip()
            clean_contact = contact.strip()

            if not clean_name or not clean_contact:
                st.warning("Please enter both your name and email/phone.")
            else:
                existing_user = users[
                    (users["Name"] == clean_name) &
                    (users["Contact"] == clean_contact)
                ]

                if existing_user.empty:
                    users_sheet.append_row([
                        clean_name,
                        clean_contact,
                        0,
                        0
                    ])

                st.session_state.user = clean_name
                st.rerun()

        st.markdown(
            """
            <div style="text-align:center;margin:25px 0;color:gray;">
            ─────── OR ───────
            </div>
            """,
            unsafe_allow_html=True
        )

        result = oauth2.authorize_button(
            name="Login with Google",
            icon="https://www.google.com/favicon.ico",
            redirect_uri="https://fingpt20.streamlit.app",
            scope="openid email profile",
            key="google",
            use_container_width=True
        )

        if result and "token" in result:
            try:
                userinfo = requests.get(
                    "https://www.googleapis.com/oauth2/v2/userinfo",
                    headers={
                        "Authorization": f"Bearer {result['token']['access_token']}"
                    },
                    timeout=10
                ).json()

                name = userinfo.get("name", "").strip()
                email = userinfo.get("email", "").strip()

                if not name or not email:
                    st.error("Could not retrieve your Google account details. Please try again.")
                    return

                users = _get_users_df()

                existing_user = users[
                    (users["Name"] == name) &
                    (users["Contact"] == email)
                ]

                if existing_user.empty:
                    users_sheet.append_row([
                        name,
                        email,
                        0,
                        0
                    ])

                st.session_state.user = name
                st.rerun()

            except Exception as e:
                st.error(f"Google login failed: {e}")
