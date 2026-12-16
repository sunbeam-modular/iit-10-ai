import streamlit as st

# step1: at the beginning -- if variable is not yet present in session state,
#   create new variable in session state with initial value.
# step2: for all further operations (read or write) access var from session state

if 'messages' not in st.session_state:
    st.session_state.messages = []

st.title("My Chatbot")

with st.sidebar:
    st.header("Settings")
    options = ["Upper", "Lower", "Toggle"]
    mode = st.selectbox("Option", options)
    count = st.slider("Message Count", min_value=2, max_value=10, value=6, step=2)

    st.header("Config")
    st.json({
        "mode": mode,
        "count": count
    })

text = st.chat_input("Enter a string")
if text:
    if mode == "Upper":
        result = text.upper()
    elif mode == "Lower":
        result = text.lower()
    elif mode == "Toggle":
        result = text.swapcase()
    else:
        result = text
    st.session_state.messages.append({"role": "user", "message": text})
    st.session_state.messages.append({"role": "assistant", "message": result})

for item in st.session_state.messages:
    with st.chat_message(item["role"]):
        st.write(item["message"])