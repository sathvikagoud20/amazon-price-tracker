import streamlit as st
from auth import create_users_table, register_user, login_user, get_user_email, get_all_user_emails
from scraper import get_amazon_price
from notifier import send_email

st.set_page_config(page_title="Amazon Price Tracker", page_icon="🛒")
create_users_table()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""

menu = st.sidebar.selectbox("Menu", ["Login", "Register"] if not st.session_state.logged_in else ["Home", "Logout"])

if menu == "Register":
    st.subheader("Create a New Account")
    reg_user = st.text_input("Username")
    reg_pass = st.text_input("Password", type="password")
    reg_email = st.text_input("Email")
    if st.button("Register"):
        if register_user(reg_user, reg_pass, reg_email):
            st.success("Account created! Please log in.")
        else:
            st.error("Username already exists.")

elif menu == "Login":
    st.subheader("Login to Your Account")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if login_user(username, password):
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success(f"Welcome {username}!")
        else:
            st.error("Invalid credentials.")

elif menu == "Logout":
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.rerun()

if st.session_state.logged_in and menu == "Home":
    st.title("📉 Amazon Price Tracker")
    st.markdown("Track price drops and get email alerts.")

    st.markdown("""
    Need help? Watch this guide to learn how to track prices and set alerts:

    [Watch the YouTube Guide](https://youtu.be/egEPPxiTt4k?si=c5khYamI-LqR4slI)
    """)

    with st.form("track_form"):
        product_url = st.text_input("🔗 Amazon Product URL")
        price_limit = st.number_input("💰 Target Price (INR)", min_value=0.0)
        submitted = st.form_submit_button("Check Now")

    if submitted:
        st.info("Fetching current price...")
        current_price = get_amazon_price(product_url)

        if current_price:
            st.success(f"📦 Current Price: ₹{current_price}")
            user_email = get_user_email(st.session_state.username)
            if current_price <= price_limit:
                st.success("Price is within your limit! Email notification sent.")
                # Send email notification
                send_email(
                    to_email=user_email,
                    subject="✅ Amazon Price Alert",
                    body=f"The product you're tracking is now ₹{current_price}!\n\n{product_url}"
                )
            else:
                st.warning("Price is still above your desired limit.")
        else:
            st.error("Couldn't retrieve the product price. Please check the URL.")
