
import streamlit as st
import requests
import html

st.title("🤖 Simple AI Chatbot")

# User Question
st.subheader("🤵 Your Question")

question = st.text_area("Enter your question", height=150)

if st.button("Send 🚀"):

    if question.strip():

        try:
            with st.spinner("🤖 AI is thinking..."):

                response = requests.post(
                    "http://127.0.0.1:8000/api/chat/ask",
                    json={"question": question},
                    timeout=60
                )

            if response.ok:

                data = response.json()
                answer = data["answer"]

                st.success("Answer received successfully!")

                # AI Answer
                st.subheader("🤖 AI Answer")

                safe_answer = html.escape(str(answer))

                st.markdown(
                    f"""
                    <div style="
                        background-color: #262730;
                        color: white;
                        padding: 20px;
                        border-radius: 10px;
                        min-height: 200px;
                        white-space: pre-wrap;
                        font-size: 16px;
                    ">
                    {safe_answer}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:
                st.error(f"API Error: {response.status_code}")
                st.write(response.text)

        except requests.exceptions.RequestException as e:
            st.error(f"Connection Error: {e}")

    else:
        st.warning("Please enter a question!")
