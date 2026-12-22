import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="ระบบคำนวณค่าขนส่งพัสดุ",
    page_icon="📦 "
)

#กำหนดราคาค่าขนส่ง
prices = {
    "ธรรมดา":40,
    "ด่วน":60,

}

#แสดงหัวข้อเว็บไซต์
st.title("📦ระบบคำนวณค่าขนส่งพัสดุ")
st.write("กรุณากรอกข้อมูลพัสดุเพื่อคำนวณค่าขนส่ง")

st.divider()

#แสดงประเภทพัสดุ
st.subheader("ประเภทการจัดส่ง")
col1, col2,= st.columns(2)
with col1:
  st.info("ธรรมดา")
  st.write("40 บาท")

with col2:
  st.info("ด่วน")
  st.write("60 บาท")


st.divider()

#แบบฟอร์มส่งพัสดุ
st.subheader("แบบฟอร์มส่งพัสดุ")
name = st.text_input("ชื่อผู้ส่ง")
ticket = st.selectbox(
    "เลือกประเภทการจัดส่ง",
    ["ธรรมดา","ด่วน"]
)
quantity = st.number_input
(
    ("น้ำหนักพัสดุ (กิโลกรัม)",
    min_value =0.5
    max_value =50.0
    value =0.5
)

#คำนวณราคาค่าขนส่ง
price = prices[ticket]
total =prices * quantity

st.write("ราคาค่าขนส่งต่อกิโลกรัม: ",price,"บาท")
st.write("น้ำหนักพัสดุ: ",quantity,"กิโลกรัม")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการส่งพัสดุ"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ส่ง")
  else:
    st.success("คำนวณค่าขนส่งเรียบร้อยแล้ว!")

    st.subheader("สรุปรายการส่งพัสดุ")

    st.write("ชื่อผู้ส่ง:",name)
    st.write("ประเภทการจัดส่ง:",ticket)
    st.write("น้ำหนักพัสดุ:",quantity,"กิโลกรัม")
    st.write("ค่าขนส่งรวม:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("BOOKING MUSIC FESTIVAL")
