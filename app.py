import streamlit as st

st.set_page_config(
    page_title="Joud CyberShield",
    page_icon="🛡️",
    layout="centered"
)

suspicious_words = [
    "verify", "urgent", "password",
    "click here", "suspended"
]

st.title("🛡️ Joud CyberShield")
st.subheader("Phishing Detection & Analysis System")

st.write(
    "Analyze suspicious email messages "
    "and identify potential phishing indicators."
)

st.divider()

email = st.text_area(
    "Paste your email message here:",
    height=180,
    placeholder="Enter email content..."
)

if st.button("🔍 Analyze Email", use_container_width=True):

    if not email.strip():
        st.warning("Please enter an email message first.")

    else:
        email_lower = email.lower()
        found_words = []

        score = 0

        for word in suspicious_words:
            if word in email_lower:
                found_words.append(word)
                score += 1

        has_link = (
            "http://" in email_lower
            or "https://" in email_lower
            or "www." in email_lower
        )

        if has_link:
            score += 2

        st.divider()
        st.subheader("Analysis Results")

        if score >= 3:
            st.error("HIGH RISK - Likely Phishing")

        elif score >= 1:
            st.warning("MEDIUM RISK - Be Careful")

        else:
            st.success("LOW RISK - No indicators detected")

        st.metric("Risk Score", f"{score}/7")

        if found_words:
            st.write("Suspicious words:", ", ".join(found_words))
        else:
            st.write("No suspicious keywords detected.")

        if has_link:
            st.warning("Warning: The message contains a link.")

        st.info(
            "Always verify the sender before clicking links "
            "or sharing personal information."
        )

        st.caption(
            "Educational tool: Results are indicators, "
            "not a guarantee that an email is safe or malicious."
        )
