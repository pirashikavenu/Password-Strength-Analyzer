<text color="secondary" size="sm">This is a replacement visual interface for your original program. It keeps the same six-point scoring logic and adds visual feedback.</text>

<CodeBlock language="python" editable>
import streamlit as st
import re
import string

st.set_page_config(
    page_title="CyberSafe",
    page_icon="🛡️",
    layout="centered"
)

COMMON_PASSWORDS = {
    "password", "password123", "123456",
    "12345678", "qwerty", "admin",
    "letmein", "welcome", "iloveyou"
}

def analyze_password(password):
    score = 0
    checks = {}

if len(password) >= 16:
        score += 2
    elif len(password) >= 12:
        score += 1

checks["At least 12 characters"] = len(password) >= 12
    checks["Uppercase letters"] = bool(re.search(r"[A-Z]", password))
    checks["Lowercase letters"] = bool(re.search(r"[a-z]", password))
    checks["Numbers"] = bool(re.search(r"[0-9]", password))
    checks["Special characters"] = any(
        c in string.punctuation for c in password
    )

for name, passed in list(checks.items())[1:]:
        if passed:
            score += 1

common = password.lower() in COMMON_PASSWORDS
    checks["Not in basic common-password list"] = not common

if common:
        score = 0

if score <= 2:
        rating = "Weak"
        color = "🔴"
    elif score <= 4:
        rating = "Moderate"
        color = "🟡"
    else:
        rating = "Strong by basic rules"
        color = "🟢"

    return score, rating, color, checks

st.title("🛡️ CyberSafe")
st.subheader("Password Strength Analyzer")

st.write(
    "Evaluate a sample password and learn how "
    "to improve its security."
)

st.warning(
    "Educational demo: use invented test passwords only. "
    "Do not enter passwords for real accounts."
)

password = st.text_input(
    "Enter a sample password",
    type="password",
    placeholder="Enter a test password"
)

if st.button("Analyze Password", type="primary"):

if not password:
        st.warning("Please enter a sample password.")

else:
        score, rating, color, checks = analyze_password(password)

st.divider()
        st.header("Security Report")

        col1, col2 = st.columns(2)

with col1:
            st.metric("Security Score", f"{score}/6")

with col2:
            st.metric("Password Length", len(password))

        st.progress(score / 6)

        st.subheader(f"{color} {rating}")

        st.write("### Security Checks")

for item, passed in checks.items():
            if passed:
                st.success(f"✅ {item}")
            else:
                st.error(f"❌ {item}")

        st.write("### Recommendations")

missing = [
            item for item, passed in checks.items()
            if not passed
        ]

if missing:
            for item in missing:
                st.write(f"• Improve: {item}")
        else:
            st.success("All basic checks passed!")

st.info(
            "This score measures simple password rules, "
            "not actual resistance to attacks. "
            "Use unique, randomly generated passwords "
            "and multifactor authentication."
        )

st.divider()
st.caption("CyberSafe | Python Cybersecurity Portfolio Project")
</CodeBlock>
