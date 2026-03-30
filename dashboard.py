import streamlit as st
import pickle
import pandas as pd
import matplotlib.pyplot as plt
import datetime

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Cybersecurity Threat Advisor",
    page_icon="🛡️",
    layout="wide"
)

# -----------------------------
# Branding Header
# -----------------------------
col_logo, col_title = st.columns([1,6])

with col_logo:
    st.image("yp_logo.png", width=90)

with col_title:
    st.title("Cybersecurity Threat Advisor")
    st.caption("Developed by YashwiP")

st.markdown("### AI-powered system for detecting cyber threats and analyzing security events.")

st.divider()

# -----------------------------
# Load ML Model
# -----------------------------
model = pickle.load(open("model.pkl","rb"))

# -----------------------------
# Severity Calculation
# -----------------------------
def calculate_severity(failed_logins, unusual_ip, malware, traffic):

    score = 0

    score += failed_logins * 0.2
    score += unusual_ip * 3
    score += malware * 5
    score += traffic * 4

    return min(score,10)


# -----------------------------
# Threat Level Classification
# -----------------------------
def get_threat_level(severity):

    if severity >= 7:
        return "HIGH"
    elif severity >= 4:
        return "MEDIUM"
    else:
        return "LOW"


# -----------------------------
# Layout Columns
# -----------------------------
col1, col2 = st.columns(2)

# -----------------------------
# Threat Input Panel
# -----------------------------
with col1:

    st.subheader("Threat Detection Inputs")

    failed_logins = st.number_input("Number of Failed Logins", min_value=0)

    unusual_ip = st.selectbox("Unusual IP Detected?", ["No","Yes"])
    malware = st.selectbox("Malware Detected?", ["No","Yes"])
    traffic = st.selectbox("Traffic Spike?", ["No","Yes"])

    unusual_ip = 1 if unusual_ip == "Yes" else 0
    malware = 1 if malware == "Yes" else 0
    traffic = 1 if traffic == "Yes" else 0


# -----------------------------
# Threat Indicator Graph
# -----------------------------
with col2:

    st.subheader("Threat Indicators Visualization")

    indicators = ["Failed Logins","Unusual IP","Malware","Traffic Spike"]
    values = [failed_logins, unusual_ip, malware, traffic]

    fig, ax = plt.subplots()
    ax.bar(indicators, values)

    ax.set_ylabel("Indicator Value")
    ax.set_title("Threat Indicators Analysis")

    st.pyplot(fig)


st.divider()

# -----------------------------
# Threat Analysis
# -----------------------------
if st.button("Analyze Threat"):

    input_data = pd.DataFrame(
        [[failed_logins, unusual_ip, malware, traffic]],
        columns=['failed_logins','unusual_ip','malware_detected','traffic_spike']
    )

    prediction = model.predict(input_data)[0]

    st.subheader("Threat Detection Result")

    st.success(f"Threat Detected: {prediction}")

    # -----------------------------
    # Recommendations
    # -----------------------------
    if prediction == "Brute Force":
        st.warning("Recommendation: Enable account lockout and multi-factor authentication.")

    elif prediction == "Malware":
        st.warning("Recommendation: Run antivirus scan and isolate the infected system.")

    elif prediction == "DDoS":
        st.warning("Recommendation: Apply firewall rules and enable traffic rate limiting.")

    else:
        st.warning("Recommendation: Monitor system activity.")


    # -----------------------------
    # Severity Score
    # -----------------------------
    severity = calculate_severity(failed_logins, unusual_ip, malware, traffic)

    st.subheader("Threat Severity Score")

    st.progress(severity / 10)

    st.write(f"Severity Level: {severity:.1f} / 10")


    # -----------------------------
    # Threat Level
    # -----------------------------
    threat_level = get_threat_level(severity)

    st.subheader("Threat Level")

    if threat_level == "HIGH":
        st.error("HIGH RISK THREAT")

    elif threat_level == "MEDIUM":
        st.warning("MEDIUM RISK THREAT")

    else:
        st.success("LOW RISK THREAT")


    # -----------------------------
    # Model Confidence
    # -----------------------------
    probabilities = model.predict_proba(input_data)

    confidence = max(probabilities[0]) * 100

    st.subheader("Model Confidence")

    st.write(f"{confidence:.2f}%")


    # -----------------------------
    # Attack Timeline
    # -----------------------------
    st.subheader("Attack Timeline")

    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    timeline_data = {
        "Time":[current_time],
        "Detected Threat":[prediction],
        "Severity":[severity],
        "Threat Level":[threat_level]
    }

    timeline_df = pd.DataFrame(timeline_data)

    st.table(timeline_df)


st.divider()

# -----------------------------
# Log File Analyzer
# -----------------------------
st.subheader("🔎 Log File Analyzer")

log_file = st.file_uploader("Upload system log file (.txt)", type=["txt"])

if log_file is not None:

    log_content = log_file.read().decode("utf-8").lower()

    st.success("Log file loaded successfully.")

    if "failed login" in log_content:
        st.error("⚠ Possible Brute Force Attack Detected")

    if "malware" in log_content:
        st.error("⚠ Malware Activity Detected")

    if "traffic spike" in log_content:
        st.warning("⚠ Possible DDoS Activity")

    if "sql" in log_content:
        st.warning("⚠ Possible SQL Injection Attempt")

    if ("failed login" not in log_content and
        "malware" not in log_content and
        "traffic spike" not in log_content and
        "sql" not in log_content):

        st.info("No obvious threat patterns detected.")


# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.markdown("© 2026 YashwiP | AI Cybersecurity Threat Advisor")