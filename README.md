# 🏦 Bank Management System

A simple bank management system built with **Python**, featuring a fully object-oriented backend and a **Streamlit** web interface on top. This project was built as a hands-on way to apply OOP concepts, file-based data persistence, and basic web app development.

---

## ✨ Features

- **Create Account** — Register a new customer with name, age, email, and a 4-digit PIN. A unique account number is auto-generated. (Applicants under 18 are not eligible)
- **Deposit Money** — Deposit funds into an account after verifying the account number and PIN (capped upto 100,000 per transaction to prevent invalid entries).
- **Withdraw Money** — Withdraw funds after PIN verification, with checks against overdrawing the balance.
- **Update Account** — Update name, email, or PIN (PIN changes require re-confirming the current PIN).
- **Delete Account** — Permanently remove an account, with a confirmation step to prevent accidental deletion.
- **Transaction History** — Track deposits and withdrawals per account.
- **Admin Panel** — A protected view for accessing the full account database, gated behind an admin passcode.

Two versions of the project are included:
- `Backend.py` — a terminal/CLI-based version of the system. 
- `app.py` — a Streamlit web app version with the same core functionality, wrapped in a UI (Home, Create Account, Deposit, Withdraw, Update, Delete, Admin Panel).

## 📸 Screenshots

**Home Page**
<img width="1824" height="832" alt="home" src="https://github.com/user-attachments/assets/78e7b035-dfb0-4511-bde1-7e5bab26a54a" />




**Admin Dashboard**
<img width="1836" height="831" alt="Admin_Dashboard" src="https://github.com/user-attachments/assets/226919bb-e702-403b-afa9-2417a7f81086" />


---

## 🛠️ Tech Stack

- **Python 3** — core logic, OOP (classes, static/class methods)
- **Streamlit** — web interface
- **JSON** — lightweight file-based data storage (`data.json`)

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- `pip`

### Installation

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
pip install -r requirements.txt
```

### Running the CLI version
```bash
python Backend.py
```

### Running the web app
```bash
streamlit run app.py
```

### Configuration
Before running, copy the example config files and fill in your own values:
```bash
cp secret.toml.example secret.toml
cp data.json.example data.json
```
`secret.toml` holds the admin access code — **do not commit your real secret.toml to version control.**

---
## ⚠️ Known Limitations

- PINs and the admin code are currently stored/compared in hard code — a hashed-credential approach (e.g. via `hashlib`) would be a natural next step for a production-grade version.
- Data is stored in a flat JSON file as a lists under a dictionary rather than a proper database; migrating to SQLite would improve reliability and scalability.

---

## 🙏 Credits

Built by: **Sarthak Gupta**

Tutorial/Ref: https://youtu.be/_aWbUudZ5Yo?si=vhx5IyMYYl4by56I

Looking forward to building and learning more! Thank you
