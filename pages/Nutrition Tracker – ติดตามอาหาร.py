import streamlit as st
import random

st.set_page_config(page_title="Nutrition Tracker", page_icon="🍽️")
st.title("🍽️ Nutrition Tracker")

# ฟังก์ชันแนะนำอาหารตามเป้าหมาย
def recommend_food(meal, goal):
    foods = {
        "ลดน้ำหนัก": {
            "เช้า": ["โอ๊ตมีลกับผลไม้", "ไข่ต้มกับผัก", "โยเกิร์ตไขมันต่ำ"],
            "กลางวัน": ["สลัดไก่", "ปลาอบกับผักนึ่ง", "ข้าวกล้องกับผักและโปรตีน"],
            "เย็น": ["ซุปผัก", "สลัดทูน่า", "อกไก่นึ่งกับผัก"]
        },
        "เพิ่มกล้ามเนื้อ": {
            "เช้า": ["ไข่เจียวกับขนมปังโฮลวีท", "สมูทตี้โปรตีน", "ข้าวโอ๊ตกับนมและถั่ว"],
            "กลางวัน": ["ข้าวกับอกไก่และผัก", "ปลาแซลมอนกับมันฝรั่ง", "เนื้อวัวไม่ติดมันกับผัก"],
            "เย็น": ["สลัดไก่ย่าง", "ไข่ต้มกับผัก", "โปรตีนเชค"]
        },
        "สุขภาพทั่วไป": {
            "เช้า": ["ขนมปังโฮลวีทกับอโวคาโด", "ผลไม้ตามฤดูกาล", "สมูทตี้ผักผลไม้"],
            "กลางวัน": ["สลัดผักรวม", "ปลาอบกับข้าวกล้อง", "ต้มจืดผักและเต้าหู้"],
            "เย็น": ["ซุปผัก", "ข้าวกล้องกับผัก", "สลัดทูน่า"]
        }
    }
    return random.choice(foods.get(goal, {}).get(meal, []))

# ตรวจสอบว่ามีข้อมูล profile
if "health_profile" in st.session_state and any(st.session_state["health_profile"].values()):
    goal = st.session_state["health_profile"].get("goal", "สุขภาพทั่วไป")
    st.subheader(f"สวัสดีคุณ {st.session_state['health_profile'].get('name','ผู้ใช้')} 👋")
    st.write("นี่คือคำแนะนำอาหารแต่ละมื้อสำหรับคุณวันนี้:")

    # แนะนำอาหารแต่ละมื้อ
    breakfast_reco = recommend_food("เช้า", goal)
    lunch_reco = recommend_food("กลางวัน", goal)
    dinner_reco = recommend_food("เย็น", goal)

    st.info(f"✨ อาหารเช้าแนะนำ: {breakfast_reco}")
    st.info(f"✨ อาหารกลางวันแนะนำ: {lunch_reco}")
    st.info(f"✨ อาหารเย็นแนะนำ: {dinner_reco}")

    # ฟอร์มบันทึกอาหาร
    with st.form("food_form"):
        breakfast = st.text_input("อาหารเช้า", breakfast_reco)
        lunch = st.text_input("อาหารกลางวัน", lunch_reco)
        dinner = st.text_input("อาหารเย็น", dinner_reco)
        submit = st.form_submit_button("บันทึกมื้ออาหาร")
        
        if submit:
            st.session_state["meals"] = {
                "เช้า": breakfast,
                "กลางวัน": lunch,
                "เย็น": dinner
            }
            st.success("✅ บันทึกอาหารเรียบร้อยแล้ว!")
            st.write("📌 มื้ออาหารวันนี้:")
            st.write(f"อาหารเช้า: {breakfast}")
            st.write(f"อาหารกลางวัน: {lunch}")
            st.write(f"อาหารเย็น: {dinner}")
else:
    st.warning("⚠️ กรุณากรอกข้อมูลสุขภาพในหน้า Homepage ก่อนนะครับ!")
