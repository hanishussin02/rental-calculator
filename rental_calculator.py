"""
MAXD 5213 Special Topics in Applied Data Science
Lab Exercise: Rental Real Estate Calculator
Description: Interactive Streamlit dashboard to calculate mortgage payments,
             cash flow, and annual rental profitability.
"""

import streamlit as st


def calculate_monthly_mortgage(principal: float, annual_interest_pct: float, loan_term_years: int) -> float:
    """
    Calculate the fixed monthly mortgage payment based on standard amortization.
    """
    if principal <= 0:
        return 0.0

    num_payments = loan_term_years * 12

    if annual_interest_pct == 0:
        return principal / num_payments

    monthly_rate = (annual_interest_pct / 100.0) / 12.0
    discount_factor = 1.0 - ((1.0 + monthly_rate) ** (-num_payments))
    monthly_mortgage = (monthly_rate / discount_factor) * principal
    return monthly_mortgage


def main():
    # Use default centered layout so title & output sit neatly in the middle
    st.set_page_config(page_title="Rental Real Estate Calculator", layout="wide")

    # ---------------------------------------------------------
    # SIDEBAR: User Inputs
    # ---------------------------------------------------------
    st.sidebar.header("Inputs")

    house_price = st.sidebar.slider(
        label="House Price",
        min_value=200000,
        max_value=2000000,
        value=500000,
        step=10000,
    )

    monthly_rent = st.sidebar.slider(
        label="Monthly Rent",
        min_value=1000,
        max_value=10000,
        value=3000,
        step=100,
    )

    max_down_payment = min(400000, house_price)
    default_down_payment = min(100000, max_down_payment)
    down_payment = st.sidebar.slider(
        label="Down Payment",
        min_value=40000,
        max_value=max_down_payment,
        value=default_down_payment,
        step=5000,
    )

    loan_term_years = st.sidebar.slider(
        label="Loan Term in Years",
        min_value=1,
        max_value=30,
        value=30,
        step=1,
    )

    annual_interest = st.sidebar.slider(
        label="Annual Interest",
        min_value=0.00,
        max_value=10.00,
        value=5.00,
        step=0.05,
        format="%.2f",
    )

    monthly_taxes = st.sidebar.slider(
        label="Monthly Taxes",
        min_value=0,
        max_value=1000,
        value=250,
        step=25,
    )

    # ---------------------------------------------------------
    # CALCULATIONS
    # ---------------------------------------------------------
    down_payment_pct = (down_payment / house_price) * 100.0
    principal = house_price - down_payment
    principal_pct = (principal / house_price) * 100.0
    monthly_rent_to_value = (monthly_rent / house_price) * 100.0
    annual_gross_rental = monthly_rent * 12

    monthly_mortgage = calculate_monthly_mortgage(
        principal=principal,
        annual_interest_pct=annual_interest,
        loan_term_years=loan_term_years,
    )

    annual_expenses = (monthly_mortgage + monthly_taxes) * 12
    annual_profit = annual_gross_rental - annual_expenses

    # ---------------------------------------------------------
    # MAIN DASHBOARD: Display Outputs (Aligned Colons)
    # ---------------------------------------------------------
    st.title("Rental Real Estate Calculator")

    profit_color = "#d93025" if annual_profit < 0 else "#098043"

    rows = [
        ("House Price", f"${house_price:,.0f}"),
        (f"Down Payment ({down_payment_pct:.0f}%)", f"${down_payment:,.0f}"),
        ("Principle", f"${principal:,.0f} ({principal_pct:.1f}%)"),
        ("Monthly Mortgage", f"${monthly_mortgage:,.0f}"),
        ("Monthly Rent-To-Value", f"{monthly_rent_to_value:.2f}%"),
        ("Annual Gross Rental", f"${annual_gross_rental:,.0f}"),
        ("Annual Profit", f"<span style='color:{profit_color};'>${annual_profit:,.0f}</span>"),
    ]

    table_html = "<table style='border-collapse: collapse; font-size: 20px;'>"
    for label, value in rows:
        table_html += (
            f"<tr style='border: none;'>"
            f"<td style='border: none; padding: 6px 12px 6px 0; font-weight: bold;'>{label}</td>"
            f"<td style='border: none; padding: 6px 10px 6px 0; font-weight: bold;'>:</td>"
            f"<td style='border: none; padding: 6px 0;'>{value}</td>"
            f"</tr>"
        )
    table_html += "</table>"

    st.markdown(table_html, unsafe_allow_html=True)


if __name__ == "__main__":
    main()