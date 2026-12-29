
"""SafeClick - Cybersecurity Analysis Assistant."""

from __future__ import annotations

import re
import streamlit as st

import api_client

from theme import (
    APP_TITLE,
    APP_TAGLINE,
    apply_theme
)

from components import render_analysis_inline


# -----------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------

st.set_page_config(
    page_title=f"{APP_TITLE} | Cyber Security",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

apply_theme(st)


# -----------------------------------------
# HIDE DEFAULT NAVIGATION
# -----------------------------------------

st.markdown(
    """
    <style>
        [data-testid="stSidebarNav"] {
            display: none !important;
        }

        [data-testid="stSidebar"] {
            display: none !important;
        }
    </style>
    """,
    unsafe_allow_html=True
)


# -----------------------------------------
# HEADER
# -----------------------------------------

header_left, header_right = st.columns(
    [3, 1],
    vertical_alignment="center"
)

with header_left:

    with st.container(key="home-hero"):

        icon_col, title_col = st.columns(
            [1, 9],
            vertical_alignment="center"
        )

        with icon_col:

            st.markdown(
                '<div class="brand-icon">🛡️</div>',
                unsafe_allow_html=True
            )

        with title_col:

            # Real page title; styled via CSS to match the original hero.
            st.title("SafeClick")

            st.markdown(
                '<div class="hero-subtitle">'
                'Your intelligent shield against digital threats.'
                '</div>',
                unsafe_allow_html=True
            )

with header_right:

    st.markdown(
        """
        <div style="text-align:right;">
            <div class="status-pill">
                <span class="status-dot"></span>
                SECURITY ASSISTANT
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


st.markdown('<hr class="section-line">', unsafe_allow_html=True)


# -----------------------------------------
# WELCOME SECTION
# -----------------------------------------

st.markdown(
    """
    <div style="margin-bottom:22px;">

        <div class="eyebrow">
            ◈ DIGITAL THREAT DETECTION
        </div>

        <h2 style="margin-top:8px; margin-bottom:5px;">
            Stay one step ahead of cyber threats.
        </h2>

        <p style="font-size:14px; color:#91a9bd;">
            Analyze suspicious messages and links before you trust them.
            Your digital safety starts here.
        </p>

    </div>
    """,
    unsafe_allow_html=True
)


# -----------------------------------------
# SECURITY FEATURE CARDS
# -----------------------------------------

feature1, feature2, feature3 = st.columns(3)

features = [
    (feature1, "🔗", "URL Analysis", "Identify suspicious links"),
    (feature2, "🎣", "Phishing Detection", "Spot fraudulent messages"),
    (feature3, "🛡️", "Threat Assessment", "Understand potential risks"),
]

for col, icon, title, description in features:

    with col:
        st.markdown(
            f"""
            <div style="
                background:rgba(15,31,48,0.75);
                border:1px solid rgba(0,229,195,0.15);
                border-radius:13px;
                padding:16px;
                min-height:105px;
                margin-bottom:15px;
            ">

                <div style="font-size:23px;">{icon}</div>

                <div style="
                    color:#e8f5ff;
                    font-weight:700;
                    margin-top:8px;
                    font-size:14px;
                ">
                    {title}
                </div>

                <div style="
                    color:#8099b0;
                    font-size:12px;
                    margin-top:4px;
                ">
                    {description}
                </div>

            </div>
            """,
            unsafe_allow_html=True
        )


# -----------------------------------------
# CHAT INITIALIZATION
# -----------------------------------------

WELCOME_MESSAGE = (
    "Hi! I'm SafeClick, your security assistant. "
    "Paste a suspicious message, a URL, or both — "
    "and I'll analyze it for phishing, digital arrest scams, "
    "malicious app lures, and suspicious URL patterns."
)

if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "assistant",
            "content": WELCOME_MESSAGE
        }
    ]


# -----------------------------------------
# CHAT SECTION
# -----------------------------------------

st.markdown(
    """
    <div style="
        display:flex;
        align-items:center;
        gap:9px;
        margin:12px 0 15px 0;
    ">

        <span style="font-size:20px;">💬</span>

        <span style="
            font-size:18px;
            font-weight:700;
            color:#eaf6ff;
        ">
            Security Analysis Chat
        </span>

    </div>
    """,
    unsafe_allow_html=True
)


# Render previous messages

for msg in st.session_state.messages:

    avatar = "🛡️" if msg["role"] == "assistant" else "👤"

    with st.chat_message(msg["role"], avatar=avatar):

        if msg["role"] == "assistant" and "analysis" in msg:

            render_analysis_inline(msg["analysis"])

        else:

            st.markdown(msg["content"])


# -----------------------------------------
# CHAT INPUT
# -----------------------------------------

user_input = st.chat_input(
    placeholder="Paste a suspicious message or URL to analyze...",
    key="chat_input"
)


# -----------------------------------------
# ANALYSIS PROCESSING
# -----------------------------------------

if user_input:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Extract URL from user input

    urls = re.findall(
        r"https?://[^\s]+|www\.[^\s]+",
        user_input
    )

    url_value = urls[0] if urls else ""

    text_value = user_input.strip()

    with st.chat_message("user", avatar="👤"):

        st.markdown(user_input)

    with st.chat_message("assistant", avatar="🛡️"):

        try:

            with st.spinner(
                "Scanning for suspicious patterns... "
                "The analysis service may take a moment to wake up."
            ):

                result = api_client.analyze(
                    text_value,
                    url_value,
                    use_ai=False
                )

            render_analysis_inline(result)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": "",
                    "analysis": result
                }
            )

        except api_client.AnalysisError as error:

            error_msg = f"Analysis failed: {error}"

            st.error(error_msg)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": error_msg
                }
            )

    st.rerun()


# -----------------------------------------
# FOOTER AND ACTIONS
# -----------------------------------------

st.markdown('<hr class="section-line">', unsafe_allow_html=True)

footer_left, footer_right = st.columns(2)

with footer_left:

    st.page_link(
        "pages/Learn.py",
        label="📖 Learn to identify cyber threats",
        use_container_width=True
    )

with footer_right:

    if st.button(
        "🗑️ Clear conversation",
        use_container_width=True
    ):

        st.session_state.messages = [
            {
                "role": "assistant",
                "content": WELCOME_MESSAGE
            }
        ]

        st.rerun()


st.markdown(
    """
    <div class="footer">

        🛡️ SafeClick &nbsp; | &nbsp;
        Stay Alert. Stay Secure.

        <br><br>

        Always verify suspicious links and messages
        before sharing personal information.

    </div>
    """,
    unsafe_allow_html=True
)
