import streamlit as st
import re
import string

st.set_page_config(
    page_title="CyberSafe",
    page_icon="🛡️",
    layout="centered"
)


st.markdown("""
<style>

/* Main purple background */
.stApp {
    background-color: #100D20;
    color: #F5EEFF;
}

/* Main content */
.block-container {
    max-width: 850px;
    padding-top: 3rem;
}

/* Headings */
h1, h2, h3 {
    color: #FFFFFF !important;
}

/* Paragraphs */
.stMarkdown p {
    color: #D5C6EE;
}

/* Password input label */
.stTextInput label,
.stTextInput label p,
div[data-testid="stWidgetLabel"] p {
    color: #F0E6FF !important;
    opacity: 1 !important;
}

/* Password input field */
.stTextInput input {
    background-color: #302346 !important;
    color: #FFFFFF !important;
    border: 1px solid #7657AB !important;
    border-radius: 10px !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Placeholder text */
.stTextInput input::placeholder {
    color: #CBB8EB !important;
    opacity: 1 !important;
    -webkit-text-fill-color: #CBB8EB !important;
}

/* Input wrapper */
div[data-baseweb="input"] {
    background-color: #302346 !important;
    border-radius: 10px !important;
}

/* Eye icon */
.stTextInput button {
    color: #D1B8FC !important;
}

/* Analyze button */
.stButton > button {
    background-color: #8656DF !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 12px 24px;
    font-weight: 600;
}

/* Button hover */
.stButton > button:hover {
    background-color: #A47AFF !important;
    color: #FFFFFF !important;
}

/* Security score cards */
div[data-testid="stMetric"] {
    background-color: #221A39;
    border: 1px solid #503C73;
    border-radius: 12px;
    padding: 16px;
}


/* Security Score and Password Length labels */

/* Fix Security Score and Password Length labels */
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] *,
[data-testid="stMetricLabel"] p {
    color: #F5EEFF !important;
    -webkit-text-fill-color: #F5EEFF !important;
    opacity: 1 !important;
}

/* Keep the numbers lavender */
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] * {
    color: #C4A1FF !important;
    -webkit-text-fill-color: #C4A1FF !important;
}

}

/* Security Score and Password Length numbers */
div[data-testid="stMetricValue"] {
    color: #C4A1FF !important;
}

/* Security score numbers */
div[data-testid="stMetricValue"] {
    color: #C4A1FF;
}

/* Progress bar */
.stProgress > div > div > div {
    background-color: #A47AFF;
}

/* Divider */
hr {
    border-color: #503C73 !important;
}

</style>
""", unsafe_allow_html=True)


COMMON_PASSWORDS = {
    "password", "password123", "123456",
    "12345678", "qwerty", "admin",
    "letmein", "welcome", "iloveyou"
}



def analyze_password(password):
    checks = {}

    checks["At least 12 characters"] = len(password) >= 12
    checks["Uppercase letters"] = bool(re.search(r"[A-Z]", password))
    checks["Lowercase letters"] = bool(re.search(r"[a-z]", password))
    checks["Numbers"] = bool(re.search(r"[0-9]", password))
    checks["Special characters"] = any(
        char in string.punctuation for char in password
    )
    checks["Not in basic common-password list"] = (
        password.lower() not in COMMON_PASSWORDS
    )

    score = sum(checks.values())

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

  

    return score, rating, color, checks


st.title("🛡️ SafeWurd")
st.subheader("Password Strength Analyzer")

st.write(
    "Evaluate a sample password and learn "
    "how to improve its security."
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

if st.button(
    "Analyze Password →",
    type="primary",
    use_container_width=True
):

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
            "This score checks basic password rules, "
            "not actual resistance to attacks. "
            "Use unique passwords and "
            "multifactor authentication."
        )

st.divider()
st.caption("SafeWurd | Python Project #1")
