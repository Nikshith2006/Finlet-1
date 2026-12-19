import traceback
import streamlit as st
from google import genai
from google.genai import types
from config import GOOGLE_API_KEYS


def ai_financial_assistant(income, budget, total):
    st.subheader("🤖 AI Financial Assistant")

    if "ai_input" not in st.session_state:
        st.session_state.ai_input = ""
    if "ai_response" not in st.session_state:
        st.session_state.ai_response = None

    def clear_all():
        st.session_state.ai_input = ""
        st.session_state.ai_response = None

    question = st.text_input(
        "Ask about your finances",
        key="ai_input",
        placeholder="Ask something like: How can I save more money?"
    )

    col1, col2, col3 = st.columns([1, 6, 1])
    with col1:
        ask_clicked = st.button("Ask AI")
    with col3:
        st.button("Clear", on_click=clear_all)

    if ask_clicked:
        if not question.strip():
            st.warning("Please enter a question first.")
            return

        if not GOOGLE_API_KEYS or not GOOGLE_API_KEYS[0]:
            st.error("AI Error: No Gemini API key found in Streamlit Secrets or .env.")
            return

        # Safely unwrap if the secret is a nested list
        raw_key = GOOGLE_API_KEYS[0]
        while isinstance(raw_key, (list, tuple)):
            raw_key = raw_key[0]
        api_key = str(raw_key).strip()

        context = f"""
You are a smart Indian personal finance assistant.

STRICT RULES:
- Always use Indian Rupees (₹), NEVER use dollars ($)
- Give structured, clear, and practical advice

User Financial Data:
Monthly Income: ₹{income}
Monthly Budget: ₹{budget}
Current Spending: ₹{total}

RESPONSE FORMAT:

1. 📊 Current Situation
2. ⚠ Problems
3. 💡 Suggestions
4. 🎯 Action Plan
5. 📈 Smart Tip
"""

        with st.spinner("🤖 Thinking..."):
            try:
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=f"{context}\nUser Question: {question}",
                    config=types.GenerateContentConfig(temperature=0.7)
                )
                if response and response.text:
                    st.session_state.ai_response = response.text
                else:
                    st.error("Received an empty response from the AI.")
            except Exception as e:
                st.error(f"AI Error: {e}")
                st.code(traceback.format_exc())

    if st.session_state.ai_response:
        st.success(st.session_state.ai_response)
