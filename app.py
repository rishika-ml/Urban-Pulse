
import streamlit as st
from langchain_core.messages import HumanMessage
from agents import get_agent


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="City Intelligence AI",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    visibility: hidden;
}

[data-testid="stSidebar"] {
    display: none;
}

[data-testid="stSidebarNav"] {
    display: none;
}

.stApp {
    background: linear-gradient(
        135deg,
        #080b18 0%,
        #10152b 50%,
        #17102c 100%
    );
    color: #ffffff;
}

.block-container {
    max-width: 1000px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    text-align: center;
    padding: 35px 15px 25px 15px;
}

.hero h1 {
    font-size: 44px;
    font-weight: 800;
    background: linear-gradient(
        90deg,
        #8be9fd,
        #a78bfa,
        #f0abfc
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 10px;
}

.hero p {
    color: #aab2d5;
    font-size: 17px;
}

.intro-heading {
    text-align: center;
    color: #e5e7ff;
    font-size: 22px;
    font-weight: 600;
    margin: 15px 0 25px 0;
}

.info-card {
    background: rgba(255,255,255,0.055);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 16px;
    padding: 22px 15px;
    text-align: center;
    min-height: 145px;
}

.info-card h3 {
    color: #d8ddff;
    font-size: 18px;
    margin-bottom: 10px;
}

.info-card p {
    color: #aab2d5;
    font-size: 13px;
}

.chat-heading {
    color: #e5e7ff;
    font-size: 23px;
    font-weight: 700;
    margin-top: 35px;
    margin-bottom: 15px;
}

.stChatMessage {
    background: rgba(255,255,255,0.045);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 15px;
    padding: 15px;
}

[data-testid="stChatInput"] {
    background: #171c35;
    border: 1px solid #454d78;
    border-radius: 15px;
}

[data-testid="stChatInput"] textarea {
    color: white !important;
}

.stButton button {
    border-radius: 10px;
    background: linear-gradient(
        90deg,
        #6366f1,
        #9333ea
    );
    color: white;
    border: none;
}

.stButton button:hover {
    border: 1px solid #a78bfa;
    color: white;
}

div[data-testid="stMarkdownContainer"] p {
    color: #e0e4ff;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>🌍 City Intelligence AI</h1>
    <p>
        Your intelligent companion for real-time weather,
        latest news and city insights.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# INTRODUCTION HEADING
# --------------------------------------------------

st.markdown("""
<div class="intro-heading">
    ✨ What can I help you with?
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# INFORMATION CARDS
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="info-card">
        <h3>🌤️ Weather Intelligence</h3>
        <p>
            Get current weather conditions,
            temperature and humidity.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <h3>📰 News Intelligence</h3>
        <p>
            Explore the latest news and
            important city updates.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="info-card">
        <h3>🤖 AI Assistant</h3>
        <p>
            Ask questions naturally and
            get intelligent responses.
        </p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# CHAT SECTION
# --------------------------------------------------

st.markdown(
    '<div class="chat-heading">💬 Chat with your City Assistant</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# DISPLAY PREVIOUS CONVERSATION
# --------------------------------------------------

for message in st.session_state.messages:

    if message.type == "human":
        with st.chat_message("user"):
            st.markdown(message.content)

    elif message.type == "ai" and message.content:
        with st.chat_message("assistant"):
            st.markdown(message.content)


# --------------------------------------------------
# CHAT INPUT
# --------------------------------------------------

prompt = st.chat_input(
    "Ask about weather, news or any city..."
)


# --------------------------------------------------
# AGENT RESPONSE
# --------------------------------------------------

if prompt:

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Analyzing your request..."):

            try:

                result = get_agent().invoke({
                    "messages": (
                        st.session_state.messages
                        + [HumanMessage(content=prompt)]
                    )
                })

                st.session_state.messages = result["messages"]

                final_response = result["messages"][-1].content

                st.markdown(final_response)

            except Exception as e:

                st.error(f"Something went wrong: {e}")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div style="
    text-align: center;
    color: #858eaf;
    font-size: 13px;
    padding: 35px 0 10px 0;
    margin-top: 25px;
    border-top: 1px solid rgba(255,255,255,0.08);
">
    Built by Rishika
</div>
""", unsafe_allow_html=True)
