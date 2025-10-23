import streamlit as st

st.set_page_config(page_title="Daily Health", page_icon="🍏")

st.title("🍏 Daily Health - แนะนำสุขภาพของคุณ")
st.sidebar.success("เลือกหน้าด้านบนเพื่อไปยังส่วนอื่น ๆ")

# ตรวจสอบ session_state
if "health_profile" not in st.session_state:
    st.session_state["health_profile"] = {
        "name": "",
        "age": "",
        "weight": "",
        "height": "",
        "activity": "",
        "goal": ""
    }

st.header("🧾 กรอกข้อมูลสุขภาพของคุณ")
name = st.text_input("ชื่อ", st.session_state["health_profile"]["name"])
age = st.text_input("อายุ", st.session_state["health_profile"]["age"])
weight = st.text_input("น้ำหนัก (kg)", st.session_state["health_profile"]["weight"])
height = st.text_input("ส่วนสูง (cm)", st.session_state["health_profile"]["height"])
activity = st.selectbox("กิจกรรมประจำวัน", ["น้อย", "ปานกลาง", "มาก"], index=0)
goal = st.selectbox("เป้าหมายสุขภาพ", ["ลดน้ำหนัก", "เพิ่มกล้ามเนื้อ", "สุขภาพทั่วไป"], index=0)

if st.button("บันทึกข้อมูล"):
    st.session_state["health_profile"]["name"] = name
    st.session_state["health_profile"]["age"] = age
    st.session_state["health_profile"]["weight"] = weight
    st.session_state["health_profile"]["height"] = height
    st.session_state["health_profile"]["activity"] = activity
    st.session_state["health_profile"]["goal"] = goal
    st.success("✅ บันทึกข้อมูลเรียบร้อยแล้ว!")

# แสดงข้อมูลผู้ใช้
if any(st.session_state["health_profile"].values()):
    st.header("📄 ข้อมูลสุขภาพของคุณ")
    for key, value in st.session_state["health_profile"].items():
        st.write(f"**{key.capitalize()} :** {value}")
