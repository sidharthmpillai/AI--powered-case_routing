import streamlit as st
import requests

st.set_page_config(page_title="Smart Case Management", layout="centered")

st.title("🧠 Smart Case Management System")
st.write("Predict Case Priority and SLA Breach Risk")

# User Inputs
description = st.text_area("Case Description")
department = st.selectbox("Department", ["IT", "HR", "Finance"])
impact = st.selectbox("Impact Level", ["Low", "Medium", "High"])

if st.button("Predict"):
    if description.strip() == "":
        st.warning("Please enter a case description")
    else:
        payload = {
            "description": description,
            "department": department,
            "impact": impact
        }

        try:
            response = requests.post(
                "http://127.0.0.1:5000/predict",
                json=payload
            )

            if response.status_code == 200:
                result = response.json()

                st.success("Prediction Successful")
                st.write(f"### 🔥 Priority: **{result['predicted_priority']}**")

                sla = "⚠️ Likely Breach" if result["sla_breach_risk"] == 1 else "✅ No Breach Risk"
                st.write(f"### ⏱ SLA Risk: **{sla}**")

            else:
                st.error(f"API Error: {response.status_code}")
            st.text(response.text)


        except Exception as e:
            st.error(f"Connection Error: {e}")
