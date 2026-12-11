
import streamlit as st

st.set_page_config(
    page_title="Fraud Message Detector",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ AI Fraud Message Detector")

st.subheader("Stay Safe from Online Scams")

st.write(
    "Check suspicious messages before you trust them."
)

message = st.text_area(
    "Paste your message here",
    placeholder="Enter your message..."
)

if st.button("Scan Message"):
    if message.strip():
        st.info(
            "Your message is ready for AI analysis. "
            "AI detection will be connected soon."
        )
    else:
        st.warning("Please enter a message first.")

st.divider()

st.caption("AI Powered Cyber Security Project")
st.caption("Developed for TN Police Hackathon 2026")
