import streamlit as st
import requests

# ຕັ້ງຄ່າ URL ຂອງ Backend
BACKEND_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(page_title="DL Chatbot", page_icon="🤖", layout="centered")

st.title("🤖 Deep Learning Chatbot")
st.markdown("---")

# ສ້າງລະບົບເກັບປະຫວັດ
if "messages" not in st.session_state:
    st.session_state.messages = []

# ສະແດງຂໍ້ຄວາມທັງໝົດ
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ສ່ວນຮັບຂໍ້ມູນ
if user_input := st.chat_input("ພິມຂໍ້ຄວາມຂອງທ່ານ..."):
    # ສະແດງຂໍ້ຄວາມ User
    with st.chat_message("user"):
        st.markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # ສົ່ງຫາ Backend
    with st.chat_message("assistant"):
        with st.spinner("ກຳລັງຄິດ..."):
            try:
                res = requests.post(BACKEND_URL, json={"message": user_input})
                if res.status_code == 200:
                    answer = res.json().get("reply")
                    st.markdown(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                else:
                    st.error(f"Error: {res.status_code}")
            except Exception as e:
                st.error("ບໍ່ສາມາດເຊື່ອມຕໍ່ Backend ໄດ້. ກະລຸນາລັນ uvicorn ກ່ອນ!")