import streamlit as st
import google.generativeai as genai
import os

# Set API Key
os.environ["GOOGLE_API_KEY"] = "AIzaSyD4WveSDzvsuoW_M-ovQ6ifh3HDZOW3_SM"
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

# Load Gemini model
model = genai.GenerativeModel("models/gemini-1.5-flash-latest")

# --- Page Setup ---
st.set_page_config(page_title="Phishing Detector", layout="centered", page_icon="🛡️")

# --- HEADER ---
st.markdown("""
    <div style="
        background: linear-gradient(90deg, #0052D4, #4364F7, #6FB1FC);
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0, 82, 212, 0.4);
    ">
        <h1 style="color:#ffffff; font-weight: 700; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;">
            🛡️ Phishing Emails/SMS Detector
        </h1>
        <p style="color:#d0e6ff; font-size:18px; margin-top: -10px;">
            Protect yourself from fraud. Use AI to detect phishing and spam messages.
        </p>
    </div>
""", unsafe_allow_html=True)

# --- Sidebar ---
st.sidebar.title("🛡️ About Cyber Fraud")
st.sidebar.markdown("""
Cyber fraud refers to crimes done using computers or the internet to steal sensitive information, money, or identity.

### ⚠️ Common Phishing Tactics:
- Fake banking emails/SMS asking for login info
- Messages pretending to be from government or delivery services
- Fake lottery or prize messages
- Threats to deactivate accounts unless action is taken

### 🧠 Stay Safe Tips:
- Never click suspicious links
- Verify sender's identity
- Use two-factor authentication
- Don't share OTPs or passwords

---
💬 **Need Help?**  
- Email: cyber@gamma.in  
- WhatsApp: +91-8067044901
""")

# --- Main UI ---
st.markdown("<h1 style='text-align: center; color: #003566; font-weight: 700;'>📨 AI-Powered Phishing Detector</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 18px; color: #333333;'>Check whether a message is <b>Spam/Phishing</b> or <b>Legitimate</b> using Google's Gemini AI model.</p>", unsafe_allow_html=True)
st.markdown("<hr style='border: 1px solid #003566;'>", unsafe_allow_html=True)

# Input with styling
st.markdown("""
    <style>
    .stTextArea>div>textarea {
        font-size: 16px;
        border: 2px solid #4364F7;
        border-radius: 8px;
        padding: 12px;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        color: #003566;
        background-color: #f0f6ff;
        resize: vertical;
    }
    .stButton>button {
        background: linear-gradient(90deg, #4364F7, #6FB1FC);
        color: white;
        font-weight: 600;
        font-size: 16px;
        padding: 10px 25px;
        border-radius: 10px;
        border: none;
        transition: background 0.3s ease;
        width: 100%;
        margin-top: 10px;
    }
    .stButton>button:hover {
        background: linear-gradient(90deg, #0052D4, #0041a3);
        cursor: pointer;
    }
    </style>
""", unsafe_allow_html=True)

user_input = st.text_area("✍️ Paste your email or SMS content here:", height=200, placeholder="e.g., You've won ₹1,00,000! Click here to claim your prize.")

# Classify Button
if st.button("🔍 Analyze Message"):
    if not user_input.strip():
        st.warning("⚠️ Please enter a message to analyze.")
    else:
        prompt = f"""
        You are a cybersecurity assistant.

        Classify the following message as either:
        - 'Phishing/Spam'
        - 'Legitimate'

        Provide a short 1-line explanation as well.

        Message:
        \"\"\"{user_input}\"\"\"
        """
        with st.spinner("Analyzing ..."):
            response = model.generate_content(prompt)
            result = response.text.strip()

            # Show results with color-coded boxes
            if "phishing" in result.lower() or "Phishing sms/email" in result.lower():
                st.markdown(f"""
                <div style="
                    background-color:#FF4C4C; 
                    color:white; 
                    padding:15px; 
                    border-radius:12px; 
                    font-size:18px; 
                    font-weight:700;
                    box-shadow: 0 4px 12px rgba(255, 76, 76, 0.5);
                    margin-top: 20px;
                ">
                    🚨 Result: {result}
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style="
                    background-color:#28A745; 
                    color:white; 
                    padding:15px; 
                    border-radius:12px; 
                    font-size:18px; 
                    font-weight:700;
                    box-shadow: 0 4px 12px rgba(40, 167, 69, 0.5);
                    margin-top: 20px;
                ">
                    ✅ Result: {result}
                </div>
                """, unsafe_allow_html=True)

# --- FOOTER ---
st.markdown("""<hr style='border: 1px solid #003566;'>""", unsafe_allow_html=True)
st.markdown("""
    <div style="text-align: center; color: grey; font-size: 14px; margin-top: 15px;">
        🚀 Built using <b>Streamlit</b> & <b>Google Gemini AI</b><br>
        Thanks to <b>Kashish Neware & Team</b> for building this app<br> 
        © 2025 CyberAware AI | <a href='mailto:support@aiclassifier.in' style="color:#003566; text-decoration:none;">Contact Support</a>
    </div>
""", unsafe_allow_html=True)

