import streamlit as st
import random

st.set_page_config(page_title="Daily Tips", page_icon="💡")
st.title("💡 Daily Health Tips")

if "health_profile" in st.session_state and any(st.session_state["health_profile"].values()):
    name = st.session_state["health_profile"]["name"]
    st.subheader(f"สวัสดีคุณ {name} 👋")
    
    # ตัวอย่างคำแนะนำสุ่ม
    tips = [
        "🥗 ดื่มน้ำให้เพียงพออย่างน้อย 8 แก้วต่อวัน",
        "🏃‍♂️ เดิน 30 นาทีทุกวันเพื่อสุขภาพหัวใจ",
        "🍎 ทานผักและผลไม้ให้ครบ 5 สีทุกวัน",
        "🛌 นอนให้เพียงพอ 7-8 ชั่วโมง",
        "🧘‍♀️ ฝึกสมาธิหรือโยคะเพื่อคลายเครียด"
    ]
    
    st.write("✨ คำแนะนำสุขภาพวันนี้:")
    for i in range(3):
        st.info(random.choice(tips))
else:
    st.warning("⚠️ กรุณากรอกข้อมูลสุขภาพในหน้า Homepage ก่อนนะครับ!")
