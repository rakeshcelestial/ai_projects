import streamlit as st
from research_agent import run_agent

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🤖",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main {
    background-color: #0f172a;
    color: white;
}

.stChatMessage {
    border-radius: 15px;
    padding: 10px;
}

.tool-box {
    background-color: #111827;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #334155;
    margin-bottom: 15px;
}

.history-box {
    background-color: #111827;
    padding: 12px;
    border-radius: 10px;
    border: 1px solid #334155;
    margin-bottom: 10px;
}

.big-title {
    font-size: 40px;
    font-weight: bold;
    color: #38bdf8;
}

.subtitle {
    color: #94a3b8;
    font-size: 18px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "tool_history" not in st.session_state:
    st.session_state.tool_history = []

# ---------------- HEADER ----------------
st.markdown('<p class="big-title">🤖 AI Research Assistant</p>', unsafe_allow_html=True)

st.markdown(
    '<p class="subtitle">LangGraph-powered Research Agent with Tool Routing</p>',
    unsafe_allow_html=True
)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("⚡ Tool Activity")

    if st.session_state.tool_history:
        for tool in reversed(st.session_state.tool_history):
            st.markdown(f"""
            <div class="tool-box">
                <h4>🛠️ {tool}</h4>
                <p style="color:#22c55e;">Completed</p>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No tools used yet.")

    st.divider()

    st.title("📚 Conversation History")

    if st.session_state.messages:
        for msg in st.session_state.messages:
            role = "👤 You" if msg["role"] == "user" else "🤖 Assistant"

            st.markdown(f"""
            <div class="history-box">
                <b>{role}</b><br>
                {msg["content"][:120]}
            </div>
            """, unsafe_allow_html=True)

# ---------------- CHAT HISTORY DISPLAY ----------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------- CHAT INPUT ----------------
user_query = st.chat_input("Ask a research question...")

if user_query:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_query
    })

    with st.chat_message("user"):
        st.markdown(user_query)

    # Assistant response
    with st.chat_message("assistant"):

        # Loading spinner
        with st.spinner("Research Agent is thinking..."):

            # Run agent
            result = run_agent(user_query, verbose=False)

            tool_used = result["tool_selected"]
            response = result["final_response"]

            # Save tool history
            st.session_state.tool_history.append(tool_used.upper())

            # TOOL DISPLAY
            st.markdown(f"""
            <div class="tool-box">
                <h3>🛠️ Current Tool Used</h3>
                <p style="font-size:20px; color:#38bdf8;">
                    {tool_used.upper()}
                </p>
            </div>
            """, unsafe_allow_html=True)

            # Final response
            st.markdown(response)

            # Save assistant response
            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })