import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression
import calendar


# ---------------- EXPENSE TABLE ----------------

def expense_table(expenses, user_expenses):

    st.subheader("📊 Expense Table")

    if user_expenses.empty:
        st.info("No expenses recorded for this month.")
        return

    df = user_expenses.copy()

    # Ensure datetime
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # Remove User column if present
    if "User" in df.columns:
        df = df.drop(columns=["User"])

    # Sort by date
    df = df.sort_values(by="Date", ascending=True)

    # Format date
    df["Date"] = df["Date"].dt.strftime("%Y-%m-%d")

    # Reset index for S.No
    df = df.reset_index(drop=True)
    df.index = df.index + 1
    df.index.name = "S.No"

    # Display table
    st.dataframe(
        df,
        use_container_width=True,
        height=400
    )


# ---------------- CHARTS ----------------

def charts_and_predictions(expenses, user_expenses):

    expenses = expenses.copy()
    user_expenses = user_expenses.copy()

    expenses["Date"] = pd.to_datetime(expenses["Date"], errors="coerce")
    user_expenses["Date"] = pd.to_datetime(user_expenses["Date"], errors="coerce")

    # ---------------- CATEGORY PIE ----------------

    st.subheader("📊 Category Distribution")

    cat = user_expenses.groupby("Category")["Amount"].sum()

    if not cat.empty and cat.sum() > 0:
        fig1, ax1 = plt.subplots()
        ax1.pie(cat, labels=cat.index, autopct="%1.1f%%")
        fig1.tight_layout()
        st.pyplot(fig1)
        plt.close(fig1)
    else:
        st.info("No category data to display.")

    # ---------------- DAILY BAR ----------------

    st.subheader("📈 Daily Spending")

    daily = user_expenses.groupby(
        user_expenses["Date"].dt.date
    )["Amount"].sum()

    if not daily.empty:
        fig2, ax2 = plt.subplots()
        daily.plot(kind="bar", ax=ax2)
        ax2.tick_params(axis="x", rotation=45)
        ax2.set_xlabel("Date")
        ax2.set_ylabel("Amount (₹)")
        fig2.tight_layout()
        st.pyplot(fig2)
        plt.close(fig2)
    else:
        st.info("No daily spending data.")

    # ---------------- MONTHLY TREND ----------------

    st.subheader("📉 Monthly Trend")

    if user_expenses.empty:
        st.info("No monthly data available.")
    else:
        selected_year = int(user_expenses["Date"].dt.year.iloc[0])

        yearly_data = expenses[
            (expenses["User"] == st.session_state.user) &
            (expenses["Date"].dt.year == selected_year)
        ]

        monthly = yearly_data.groupby(
            yearly_data["Date"].dt.month
        )["Amount"].sum()

        monthly = monthly.reindex(range(1, 13), fill_value=0)

        month_names = [
            "Jan", "Feb", "Mar", "Apr", "May", "Jun",
            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
        ]

        fig3, ax3 = plt.subplots()
        ax3.plot(month_names, monthly.values, marker="o")
        ax3.set_xlabel("Month")
        ax3.set_ylabel("Total Spending (₹)")
        fig3.tight_layout()
        st.pyplot(fig3)
        plt.close(fig3)

    # ---------------- PREDICTION ----------------

    st.subheader("🔮 Month-End Prediction")

    cum = user_expenses.groupby(
        user_expenses["Date"].dt.day
    )["Amount"].sum().cumsum()

    if len(cum) > 1 and cum.notnull().all():
        selected_year = int(user_expenses["Date"].dt.year.iloc[0])
        selected_month = int(user_expenses["Date"].dt.month.iloc[0])
        days_in_month = calendar.monthrange(selected_year, selected_month)[1]

        X = np.array(cum.index).reshape(-1, 1)
        y = cum.values

        model = LinearRegression()
        model.fit(X, y)

        future_days = np.arange(1, days_in_month + 1)
        pred = np.maximum(0, model.predict(future_days.reshape(-1, 1)))

        fig4, ax4 = plt.subplots()
        ax4.plot(cum.index, y, marker="o", label="Actual")
        ax4.plot(future_days, pred, linestyle="--", label="Prediction")
        ax4.set_xlabel("Day of Month")
        ax4.set_ylabel("Cumulative Spending (₹)")
        ax4.legend()
        fig4.tight_layout()
        st.pyplot(fig4)
        plt.close(fig4)
    else:
        st.info("Not enough data for prediction.")


# ---------------- SMART SUGGESTIONS ----------------

def smart_suggestions(total, budget):

    st.subheader("💡 Smart Suggestions")

    if budget == 0:
        st.warning("⚠ Please set a monthly budget first.")
        return

    percent = (total / budget) * 100

    if percent > 100:
        st.error("🚨 You exceeded your monthly budget!")
        st.write("• 💳 Reduce unnecessary shopping.")
        st.write("• 🍔 Limit food delivery expenses.")
        st.write("• 📊 Track daily expenses carefully.")

    elif percent > 80:
        st.warning("⚠ You already spent more than 80% of your budget.")
        st.write("• 📉 Reduce entertainment spending.")
        st.write("• 🛍 Avoid impulse shopping.")
        st.write("• 💰 Try saving remaining income.")

    elif percent > 50:
        st.info("📊 You used around half of your budget.")
        st.write("• 👍 Your spending is balanced.")
        st.write("• 💡 Keep tracking expenses daily.")

    else:
        st.success("✅ Excellent! Your spending is healthy this month.")
        st.write("• 💰 You are saving well.")
        st.write("• 📈 Consider investing some savings.")
        st.write("• 🧠 Maintain this spending discipline.")
