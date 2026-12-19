# 💼 Finlet — AI-Powered Personal Finance & Budget Monitoring System

Finlet is a full-stack personal finance web application built with **Python**, **Streamlit**, **Google Sheets API**, and **Google Gemini AI**. It helps users track daily expenses, visualize spending habits, forecast month-end expenditure using Machine Learning, and receive personalized financial advice in Indian Rupees (₹).

---

## ✨ Key Features

- **🔐 Dual Authentication System:** Secure login supporting both standard user registration and **Google OAuth 2.0** sign-in (`streamlit-oauth`).
- **☁️ Cloud Database Integration:** Real-time read/write persistence powered by **Google Sheets API (`gspread`)** with cached resource connections (`@st.cache_resource`) for fast performance.
- **📊 Interactive Financial Dashboard:**
  - Month & year filtering with automatic **IST (`Asia/Kolkata`)** timezone handling.
  - Real-time KPI tracking: **Monthly Income**, **Total Spent**, **Savings**, and **Financial Health Score** (categorized from *Bad* to *Excellent*).
  - Smart sidebar controls that sync income and budget updates to Google Sheets only when values change.
- **🤖 AI Financial Assistant (Gemini AI):**
  - Powered by the **`google-genai` SDK (`gemini-3.5-flash-lite`)**.
  - Context-aware prompt engineering that analyzes live user income, budget, and spending to deliver structured, INR-focused financial advice (*Current Situation, Problems, Suggestions, Action Plan, Smart Tip*).
- **📈 Data Visualization & ML Forecasting:**
  - **Category Distribution** (Pie Chart)
  - **Daily Spending** (Bar Chart)
  - **Monthly Spending Trend** (Line Chart)
  - **Month-End Expense Prediction** using **Linear Regression (`scikit-learn`)** dynamically scaled to the exact number of days in the selected month.
- **💡 Rule-Based Smart Suggestions:** Automated budget alerts and actionable tips when spending crosses 50%, 80%, or 100% of the monthly budget.
- **🗓️ Natural Language Date Helper:** Utility function (`utils.py`) using `python-dateutil` to parse spoken/relative dates such as *"today"*, *"yesterday"*, and *"day before yesterday"*.

---

## 🛠️ Tech Stack

| Category | Technologies |
| :--- | :--- |
| **Language** | Python |
| **Frontend / Web App** | Streamlit |
| **AI / LLM** | Google Gemini API (`google-genai`, `gemini-3.5-flash-lite`) |
| **Database / Storage** | Google Sheets API (`gspread`, `google-auth`) |
| **Authentication** | Google OAuth 2.0 (`streamlit-oauth`, `requests`) |
| **Data & ML** | Pandas, NumPy, Matplotlib, Scikit-learn (`LinearRegression`) |
| **Utilities & Deployment** | `python-dotenv`, `python-dateutil`, `pytz`, GitHub, Streamlit Cloud |

---

## 📂 Project Structure

```text
Finlet/
├── app.py                        # Entry point & session routing (Login / Dashboard)
├── auth.py                       # Standard login & Google OAuth 2.0 flow
├── config.py                     # Centralized API key & OAuth configuration
├── database.py                   # Cached Google Sheets API connection
├── utils.py                      # IST date-parsing utilities
├── requirements.txt              # Project dependencies
└── features/
    ├── __init__.py
    ├── ai_assistant.py           # Gemini AI financial assistant
    ├── dashboard.py              # Main dashboard layout, metrics & expense form
    └── dashboard_sections.py     # Expense table, Matplotlib charts, ML prediction & alerts
