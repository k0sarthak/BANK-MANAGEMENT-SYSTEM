# BANK MANAGEMENT SYSTEM
# Streamlit Version
#
# Features:
# - Create bank account
# - Deposit money
# - Withdraw money
# - Update account information
# - Delete account
# - Transaction history
# - Protected Admin Dashboard
# - Admin-only access to names and account numbers

import json
import random
import string
import re
from pathlib import Path
from datetime import datetime

import streamlit as st

DATABASE = Path("data.json")
DEFAULT_ADMIN_CODE = "111101"
st.set_page_config(
    page_title="MyBank",
    page_icon="🏦",
    layout="wide",
)
def load_data():
    """
    Load data from JSON.

    Also supports the old format where account number
    was stored as 'accountNo.'.
    """

    if not DATABASE.exists():
        return []

    try:
        with open(DATABASE, "r") as file:
            data = json.load(file)

        # Migrate old database format
        for account in data:

            if "accountNo." in account:
                account["account_no"] = account.pop("accountNo.")

            # Keep PIN as string
            if "pin" in account:
                account["pin"] = str(account["pin"])

            # Add transaction history to old accounts
            if "transactions" not in account:
                account["transactions"] = []

        save_data(data)

        return data

    except (json.JSONDecodeError, OSError):
        return []


def save_data(data):
    """Save database to JSON."""

    with open(DATABASE, "w") as file:
        json.dump(data, file, indent=4)
def generate_account_number(data):
    """Generate a unique 9-digit account number."""

    existing_accounts = {
        account.get("account_no")
        for account in data
    }

    while True:

        account_no = "".join(
            random.choices(
                string.digits,
                k=9
            )
        )

        if account_no not in existing_accounts:
            return account_no


def validate_email(email):
    """Basic email validation."""

    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

    return re.match(pattern, email) is not None


def find_account(data, account_no, pin):
    """Find account using account number and PIN."""

    for account in data:

        if (
            account.get("account_no") == account_no
            and account.get("pin") == pin
        ):
            return account

    return None


def add_transaction(account, transaction_type, amount):
    """Add transaction to transaction history."""

    transaction = {
        "type": transaction_type,
        "amount": amount,
        "date": datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        )
    }

    account.setdefault(
        "transactions",
        []
    ).append(transaction)
def get_admin_code():
    """
    Get admin code.

    If Streamlit secrets contains ADMIN_CODE,
    that will be used.

    Otherwise DEFAULT_ADMIN_CODE is used for local testing.
    """

    try:
        return st.secrets["ADMIN_CODE"]

    except Exception:
        return DEFAULT_ADMIN_CODE


def admin_login():
    """Display admin authentication interface."""

    st.subheader("🔐 Admin Authentication")

    st.warning(
        "This area contains confidential banking information."
    )

    code = st.text_input(
        "Enter Admin Secret Passcode",
        type="password",
        max_chars=50,
    )

    if st.button(
        "🔓 Authenticate",
        type="primary"
    ):

        if code == get_admin_code():

            st.session_state.admin_authenticated = True

            st.success(
                "✅ Admin authentication successful."
            )

            st.rerun()

        else:

            st.session_state.admin_authenticated = False

            st.error(
                "❌ Authentication failed."
            )
if "data" not in st.session_state:
    st.session_state.data = load_data()


if "admin_authenticated" not in st.session_state:
    st.session_state.admin_authenticated = False


data = st.session_state.data
st.sidebar.title("🏦 MyBank")

st.sidebar.caption(
    "Secure Bank Management System"
)

st.sidebar.divider()


menu = st.sidebar.radio(
    "Select Operation",
    [
        "🏠 Home",
        "➕ Create Account",
        "💰 Deposit Money",
        "💸 Withdraw Money",
        "✏️ Update Account",
        "🗑️ Delete Account",
        "🔐 Admin Panel",
    ]
)
st.markdown(
    "# 🏦 MyBank"
)

st.caption(
    "Simple and secure bank management system"
)

st.divider()
if menu == "🏠 Home":

    st.subheader("Welcome to MyBank 👋")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Bank Status",
            "ONLINE"
        )

    with col2:
        st.metric(
            "Your Security",
            "Protected 🔒"
        )

    with col3:
        st.metric(
            "Admin Access",
            "Restricted"
        )

    st.divider()

    st.info(
        """
        **Privacy Notice**

        Account names, account numbers and the complete
        database are restricted to authorized administrators.

        Normal users can only access their own account by
        providing their account number and PIN.
        """
    )

    st.markdown("### Available Services")

    col1, col2 = st.columns(2)

    with col1:
        st.write("➕ Create Account")
        st.write("💰 Deposit Money")
        st.write("💸 Withdraw Money")

    with col2:
        st.write("✏️ Update Account")
        st.write("🗑️ Delete Account")
        st.write("🔐 Protected Admin Panel")

elif menu == "➕ Create Account":

    st.subheader("➕ Create New Bank Account")

    with st.form("create_account"):

        name = st.text_input(
            "Full Name"
        )

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=120,
            value=18
        )

        email = st.text_input(
            "Email Address"
        )

        pin = st.text_input(
            "Create 4-Digit PIN",
            type="password",
            max_chars=4
        )

        confirm_pin = st.text_input(
            "Confirm PIN",
            type="password",
            max_chars=4
        )

        submit = st.form_submit_button(
            "Create Account",
            type="primary"
        )

    if submit:

        if not name.strip():

            st.error(
                "Please enter your name."
            )

        elif age < 18:

            st.error(
                "You must be at least 18 years old."
            )

        elif not validate_email(email):

            st.error(
                "Please enter a valid email address."
            )

        elif not pin.isdigit() or len(pin) != 4:

            st.error(
                "PIN must contain exactly 4 digits."
            )

        elif pin != confirm_pin:

            st.error(
                "PINs do not match."
            )

        else:

            account_no = generate_account_number(
                data
            )

            new_account = {
                "name": name.strip(),
                "age": int(age),
                "email": email.strip(),
                "pin": pin,
                "account_no": account_no,
                "balance": 0,
                "transactions": []
            }

            data.append(new_account)

            save_data(data)

            st.success(
                "🎉 Account created successfully!"
            )

            st.info(
                f"""
                **Account Number:** `{account_no}`

                **Name:** {name}

                **Initial Balance:** ₹0

                Keep your account number and PIN safe.
                """
            )

elif menu == "💰 Deposit Money":

    st.subheader("💰 Deposit Money")

    account_no = st.text_input(
        "Account Number"
    )

    pin = st.text_input(
        "PIN",
        type="password",
        max_chars=4
    )

    amount = st.number_input(
        "Amount",
        min_value=0.0,
        step=100.0
    )

    if st.button(
        "Deposit Money",
        type="primary"
    ):

        account = find_account(
            data,
            account_no,
            pin
        )

        if account is None:

            st.error(
                "❌ Invalid account number or PIN."
            )

        elif amount <= 0:

            st.error(
                "Amount must be greater than ₹0."
            )

        elif amount > 100000:

            st.error(
                "Maximum deposit allowed is ₹1,00,000."
            )

        else:

            account["balance"] += amount

            add_transaction(
                account,
                "Deposit",
                amount
            )

            save_data(data)

            st.success(
                f"₹{amount:,.2f} deposited successfully!"
            )

            st.metric(
                "New Balance",
                f"₹{account['balance']:,.2f}"
            )

elif menu == "💸 Withdraw Money":

    st.subheader("💸 Withdraw Money")

    account_no = st.text_input(
        "Account Number"
    )

    pin = st.text_input(
        "PIN",
        type="password",
        max_chars=4
    )

    amount = st.number_input(
        "Amount",
        min_value=0.0,
        step=100.0
    )

    if st.button(
        "Withdraw Money",
        type="primary"
    ):

        account = find_account(
            data,
            account_no,
            pin
        )

        if account is None:

            st.error(
                "❌ Invalid account number or PIN."
            )

        elif amount <= 0:

            st.error(
                "Amount must be greater than ₹0."
            )

        elif amount > account["balance"]:

            st.error(
                "❌ Insufficient balance."
            )

        else:

            account["balance"] -= amount

            add_transaction(
                account,
                "Withdrawal",
                amount
            )

            save_data(data)

            st.success(
                f"₹{amount:,.2f} withdrawn successfully!"
            )

            st.metric(
                "Remaining Balance",
                f"₹{account['balance']:,.2f}"
            )

elif menu == "✏️ Update Account":

    st.subheader("✏️ Update Account Information")

    account_no = st.text_input(
        "Account Number"
    )

    pin = st.text_input(
        "Current PIN",
        type="password",
        max_chars=4
    )

    update_type = st.selectbox(
        "Information to update",
        [
            "Name",
            "Email",
            "PIN"
        ]
    )

    account = find_account(
        data,
        account_no,
        pin
    )

    if update_type == "Name":

        new_name = st.text_input(
            "New Name"
        )

        if st.button(
            "Update Name"
        ):

            if account is None:

                st.error(
                    "Invalid account number or PIN."
                )

            elif not new_name.strip():

                st.error(
                    "Name cannot be empty."
                )

            else:

                account["name"] = new_name.strip()

                save_data(data)

                st.success(
                    "✅ Name updated successfully!"
                )


    elif update_type == "Email":

        new_email = st.text_input(
            "New Email"
        )

        if st.button(
            "Update Email"
        ):

            if account is None:

                st.error(
                    "Invalid account number or PIN."
                )

            elif not validate_email(new_email):

                st.error(
                    "Enter a valid email."
                )

            else:

                account["email"] = new_email.strip()

                save_data(data)

                st.success(
                    "✅ Email updated successfully!"
                )


    elif update_type == "PIN":

        new_pin = st.text_input(
            "New 4-Digit PIN",
            type="password",
            max_chars=4
        )

        confirm_pin = st.text_input(
            "Confirm New PIN",
            type="password",
            max_chars=4
        )

        if st.button(
            "Update PIN"
        ):

            if account is None:

                st.error(
                    "Invalid account number or PIN."
                )

            elif not new_pin.isdigit() or len(new_pin) != 4:

                st.error(
                    "PIN must contain exactly 4 digits."
                )

            elif new_pin != confirm_pin:

                st.error(
                    "PINs do not match."
                )

            else:

                account["pin"] = new_pin

                save_data(data)

                st.success(
                    "✅ PIN updated successfully!"
                )

elif menu == "🗑️ Delete Account":

    st.subheader("🗑️ Delete Bank Account")

    st.warning(
        "⚠️ Account deletion is permanent."
    )

    account_no = st.text_input(
        "Account Number"
    )

    pin = st.text_input(
        "PIN",
        type="password",
        max_chars=4
    )

    account = find_account(
        data,
        account_no,
        pin
    )

    if account:

        st.info(
            f"Account found. Current balance: "
            f"₹{account['balance']:,.2f}"
        )

    if st.button(
        "Delete Account",
        type="primary"
    ):

        if account is None:

            st.error(
                "Invalid account number or PIN."
            )

        elif account["balance"] != 0:

            st.error(
                "Withdraw all money before deleting "
                "the account."
            )

        else:

            data.remove(account)

            save_data(data)

            st.success(
                "✅ Account deleted successfully."
            )


elif menu == "🔐 Admin Panel":


    if not st.session_state.admin_authenticated:

        admin_login()

    else:

        st.subheader("🛡️ Administrator Dashboard")

        st.success(
            "🔓 Admin access granted"
        )

        if st.button(
            "🔒 Logout Admin"
        ):

            st.session_state.admin_authenticated = False

            st.rerun()

        st.divider()

        total_accounts = len(data)

        total_balance = sum(
            account.get("balance", 0)
            for account in data
        )

        total_transactions = sum(
            len(
                account.get(
                    "transactions",
                    []
                )
            )
            for account in data
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Total Accounts",
                total_accounts
            )

        with col2:

            st.metric(
                "Total Balance",
                f"₹{total_balance:,.2f}"
            )

        with col3:

            st.metric(
                "Transactions",
                total_transactions
            )

        st.divider()

        st.subheader(
            "🔒 Confidential Account Database"
        )

        st.warning(
            "Only authorized administrators can view "
            "account names and account numbers."
        )

        if not data:

            st.info(
                "No accounts exist."
            )

        else:

            for index, account in enumerate(data, 1):

                with st.expander(
                    f"👤 Account #{index}"
                ):

                    col1, col2 = st.columns(2)

                    with col1:

                        st.write(
                            f"**Account Holder:** "
                            f"{account.get('name', 'N/A')}"
                        )

                        st.write(
                            f"**Account Number:** "
                            f"`{account.get('account_no', 'N/A')}`"
                        )

                        st.write(
                            f"**Age:** "
                            f"{account.get('age', 'N/A')}"
                        )

                        st.write(
                            f"**Email:** "
                            f"{account.get('email', 'N/A')}"
                        )

                    with col2:

                        st.metric(
                            "Balance",
                            f"₹{account.get('balance', 0):,.2f}"
                        )

                        st.write(
                            f"**Transactions:** "
                            f"{len(account.get('transactions', []))}"
                        )
                    transactions = account.get(
                        "transactions",
                        []
                    )

                    if transactions:

                        st.write(
                            "### Transaction History"
                        )

                        st.dataframe(
                            transactions,
                            use_container_width=True,
                            hide_index=True
                        )

                    else:

                        st.caption(
                            "No transactions yet."
                        )