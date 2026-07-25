import time
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

# ---------------------------------------------------------
# Load Environment Variables
# ---------------------------------------------------------


# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="Hotel booking Chatbot",
    page_icon="🏨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------
# Premium Custom CSS Styling
# ---------------------------------------------------------
st.markdown(
    """
    <style>
    /* Main Background Aesthetics */
    .stApp {
        background-color: #0f172a;
        color: #f8fafc;
    }

    /* Hero Header Card */
    .hero-card {
        background: linear-gradient(135deg, #1e1b4b 0%, #312e81 50%, #4338ca 100%);
        padding: 36px;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 25px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    .hero-card h1 {
        color: #ffffff;
        font-size: 2.5rem;
        font-weight: 800;
        margin-bottom: 8px;
        letter-spacing: -0.5px;
    }
    .hero-card p {
        color: #c7d2fe;
        font-size: 1.1rem;
        margin: 0;
    }

    /* Container Glassmorphism Cards */
    .glass-card {
        background: rgba(30, 41, 59, 0.7);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
    }

    /* Primary CTA Button */
    div.stButton > button:first-child {
        background: linear-gradient(90deg, #6366f1 0%, #8b5cf6 100%);
        color: white;
        font-weight: 700;
        font-size: 1.15rem;
        border: none;
        padding: 14px 28px;
        border-radius: 12px;
        width: 100%;
        cursor: pointer;
        box-shadow: 0 4px 18px rgba(99, 102, 241, 0.4);
        transition: all 0.25s ease;
    }
    div.stButton > button:first-child:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 22px rgba(99, 102, 241, 0.6);
    }

    /* Response Display Box */
    .response-card {
        background: rgba(15, 23, 42, 0.85);
        border-left: 5px solid #6366f1;
        padding: 24px;
        border-radius: 12px;
        color: #f1f5f9;
        font-size: 1.05rem;
        line-height: 1.7;
        margin-top: 15px;
        box-shadow: 0 6px 20px rgba(0,0,0,0.25);
    }
    </style>
""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# Hero Banner
# ---------------------------------------------------------
st.markdown(
    """
    <div class="hero-card">
        <h1>🏨 Hotel booking Chatbot</h1>
        <p>Your 24/7 Intelligent Companion for Hotel Bookings, Facilities & Travel Accommodations</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# Sidebar - Quick Sample Questions & Topics
# ---------------------------------------------------------
st.sidebar.title("💡 Suggested Queries")
st.sidebar.caption("Click or copy these topics to ask:")

sample_queries = [
    "What are the check-in and check-out times?",
    "How do refund policies work for late cancellations?",
    "What's the difference between Deluxe and Executive suites?",
    "Tips for finding cheap room discounts during holiday season?",
]

selected_sample = st.sidebar.radio(
    "Quick Select Sample Question:",
    options=["Custom Query"] + sample_queries,
    index=0,
)

# Populate input default based on sidebar click
default_prompt = (
    "" if selected_sample == "Custom Query" else selected_sample
)

st.sidebar.markdown("---")
st.sidebar.info(
    """
    ℹ️ **Scope Information:**  
    This AI specifically assists with **hotel bookings, room types, amenities, payment options, and travel accommodations**.
    """
)

# ---------------------------------------------------------
# Main Chat Layout
# ---------------------------------------------------------
col_left, col_right = st.columns([3, 2], gap="large")

with col_left:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("💬 Ask Your Booking Question")

    user_question = st.text_area(
        "Enter your query below:",
        value=default_prompt,
        height=140,
        placeholder="e.g., What documents do I need during hotel check-in?",
        help="Ask anything related to hotel reservations, amenities, policies, or pricing.",
    )

    st.markdown("<br>", unsafe_allow_html=True)
    ask_button = st.button("✨ Ask AI Assistant")
    st.markdown("</div>", unsafe_allow_html=True)

with col_right:
    st.subheader("📌 Covered Topics")
    st.markdown(
        """
        - 🔍 **Hotel & Room Search**
        - 🛏️ **Room Categories & Amenities**
        - ⏰ **Check-In / Check-Out Guidelines**
        - 💳 **Pricing, Discounts & Payments**
        - 🔄 **Cancellation & Refund Policies**
        - 🗺️ **Nearby Attractions & Reviews**
        """
    )

st.markdown("---")

# ---------------------------------------------------------
# LangChain Execution & Response Handler
# ---------------------------------------------------------
if ask_button:
    if not user_question.strip():
        st.warning("⚠️ Please enter a question before submitting.")
    else:
        with st.spinner("🤖 Consulting GrandStay Booking AI..."):
            time.sleep(0.5)  # Smooth transition delay

            try:
                # Initialize ChatGroq LLM
                llm = ChatGroq(
    groq_api_key=st.secrets["GROQ_API_KEY"],
    model="llama-3.1-8b-instant",
    temperature=0.3,
)

                # Prompt Template
                prompt = ChatPromptTemplate.from_template(
                    """
You are a Hotel Booking Assistant.

Your job is to answer only hotel booking and accommodation-related questions.

Topics include:
- Hotel search
- Room booking
- Room types
- Hotel facilities and amenities
- Check-in and check-out
- Room availability
- Pricing and discounts
- Cancellation and refund policies
- Payment methods
- Hotel locations
- Nearby attractions
- Guest reviews and ratings
- Travel accommodation tips

If the user asks anything outside hotel booking or accommodation,
reply:

"Sorry, I only answer hotel booking and accommodation-related questions."

Question:
{question}

Provide:

1. Simple explanation
2. Step-by-step guidance
3. Best practices
4. Precautions or important notes if needed
"""
                )

                chain = prompt | llm
                response = chain.invoke({"question": user_question})

                # Display Response Header
                st.subheader("🤖 AI Assistant Response")

                # Format Output Banner
                if (
                    "Sorry, I only answer hotel booking"
                    in response.content
                ):
                    st.info(f"ℹ️ {response.content}")
                else:
                    st.markdown(
                        f"""
                        <div class="response-card">
                            {response.content}
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

            except Exception as e:
                st.error(
    f"⚠️ Error: {e}"
)

# ---------------------------------------------------------
# Footer Information
# ---------------------------------------------------------
st.markdown("<br><br>", unsafe_allow_html=True)
with st.expander("ℹ️ Tech Stack Details"):
    st.markdown(
        """
        - **LLM Engine:** Groq (`llama-3.1-8b-instant`)
        - **Framework:** LangChain (`ChatGroq`, `ChatPromptTemplate`)
        - **UI Interface:** Streamlit (Custom Dark CSS Theme)
        """
    )