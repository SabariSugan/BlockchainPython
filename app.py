import streamlit as st
import hashlib

st.set_page_config(page_title="Blockchain Simulator", layout="centered")

st.title("Blockchain Simulator")

if "transactions" not in st.session_state:
    st.session_state.transactions = []

sender = st.text_input("Sender")
receiver = st.text_input("Receiver")
amount = st.text_input("Amount")

def generate_hash(transaction: str) -> str:
    return hashlib.sha256(transaction.encode()).hexdigest()

def send_transaction(sender: str, receiver: str, amount: str):
    transaction = f"Sender: {sender} | Receiver: {receiver} | Amount: {amount}"
    hash_value = generate_hash(transaction)
    full_transaction = f"{transaction} | Hash: {hash_value}"
    st.session_state.transactions.append(full_transaction)

if st.button("Send Transaction"):
    if sender and receiver and amount:
        send_transaction(sender, receiver, amount)
        st.success("Transaction added!")
    else:
        st.warning("Please fill in all fields.")

st.subheader("Transaction History")
if st.session_state.transactions:
    for t in reversed(st.session_state.transactions):
        st.text(t)
else:
    st.info("No transactions yet.")
