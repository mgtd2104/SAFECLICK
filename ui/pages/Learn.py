
"""SafeClick Learn page - Cybersecurity Awareness Center."""

from __future__ import annotations

import streamlit as st

from theme import apply_theme


# -----------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------

st.set_page_config(
    page_title="Learn | SafeClick",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

apply_theme(st)


# -----------------------------------------
# HEADER
# -----------------------------------------

st.markdown(
    """
    <div style="display:flex; align-items:center; gap:15px;">

        <div class="brand-icon">🛡️</div>

        <div>
            <div class="hero-title">
                Safe<span>Click</span>
            </div>

            <div class="hero-subtitle">
                Cybersecurity Awareness Center
            </div>
        </div>

    </div>

    <hr class="section-line">

    <div class="eyebrow">KNOWLEDGE IS YOUR FIRST LINE OF DEFENCE</div>

    <h1 style="margin-top:10px;">
        Learn to spot the patterns.
    </h1>

    <p style="color:#91a9bd; font-size:15px;">
        Understand common digital threats, recognize warning signs,
        and protect yourself before you click.
    </p>
    """,
    unsafe_allow_html=True
)


# -----------------------------------------
# INTRODUCTION CARD
# -----------------------------------------

st.markdown(
    """
    <div style="
        background:linear-gradient(120deg,
        rgba(0,229,195,0.10),
        rgba(15,35,55,0.85));
        border:1px solid rgba(0,229,195,0.25);
        border-radius:16px;
        padding:22px;
        margin:20px 0;
    ">

        <div style="font-size:27px;">🎓</div>

        <h3 style="margin:8px 0;">
            Think before you click.
        </h3>

        <p style="color:#a8bfd1; margin-bottom:0;">
            Scams work by creating fear, urgency, or excitement so you act
            before you think. These guides help you slow down and check
            before you click, pay, or install.
        </p>

    </div>
    """,
    unsafe_allow_html=True
)


# -----------------------------------------
# THREAT CATEGORIES
# -----------------------------------------

phishing, digital_arrest, fake_apps, bad_urls, habits = st.tabs(
    [
        "🎣 Phishing",
        "⚠️ Digital Arrest",
        "📱 Fake Apps",
        "🔗 Suspicious URLs",
        "🛡️ Good Habits"
    ]
)


# -----------------------------------------
# REUSABLE GUIDE COMPONENTS
# -----------------------------------------

def section_heading(title: str, description: str):
    st.markdown(
        f"""
        <div style="margin-bottom:18px;">

            <div class="eyebrow">SECURITY AWARENESS GUIDE</div>

            <h2 style="margin-top:8px;">{title}</h2>

            <p style="color:#91a9bd;">{description}</p>

        </div>
        """,
        unsafe_allow_html=True
    )


def checklist_card(title: str, items: list[str], icon: str):
    st.markdown(
        f"""
        <div style="
            background:rgba(17,30,47,0.78);
            border:1px solid rgba(110,150,180,0.17);
            border-radius:14px;
            padding:17px;
            margin-bottom:12px;
        ">

            <div style="
                color:#00e5c3;
                font-weight:700;
                font-size:15px;
                margin-bottom:12px;
            ">
                {icon} &nbsp; {title}
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    for item in items:
        st.markdown(
            f"""
            <div style="
                display:flex;
                gap:10px;
                padding:7px 5px;
                color:#b9ccdd;
                font-size:14px;
            ">
                <span style="color:#00e5c3;">◈</span>
                <span>{item}</span>
            </div>
            """,
            unsafe_allow_html=True
        )


def tip_card(text: str):
    st.markdown(
        f"""
        <div style="
            background:rgba(0,229,195,0.055);
            border-left:3px solid #00e5c3;
            border-radius:8px;
            padding:14px 17px;
            margin-top:18px;
        ">
            <div style="
                color:#00e5c3;
                font-size:11px;
                font-weight:700;
                letter-spacing:1px;
                margin-bottom:6px;
            ">
                💡 SECURITY TIP
            </div>

            <div style="color:#c0d2e2; font-size:13px;">
                {text}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# -----------------------------------------
# 1. PHISHING
# -----------------------------------------

with phishing:

    section_heading(
        "Phishing Messages",
        "Messages that imitate a trusted sender to get you to act fast."
    )

    col1, col2 = st.columns(2, gap="large")

    with col1:

        checklist_card(
            "Warning Signs",
            [
                "Urgency or a deadline: act now, within 24 hours.",
                "A generic greeting instead of your name.",
                "A request for passwords, OTPs, card details, or KYC documents.",
                "A payment link or account number that does not match the organisation.",
                "A link whose address looks almost, but not exactly, right."
            ],
            "🚨"
        )

    with col2:

        checklist_card(
            "What You Should Do",
            [
                "Do not reply, click, or download anything from the message.",
                "Contact the organisation using a number you look up yourself.",
                "Report and delete the message once you have checked."
            ],
            "🛡️"
        )

    tip_card(
        'Common trick: a message says your account will be closed today '
        'unless you "verify" it.'
    )


# -----------------------------------------
# 2. DIGITAL ARREST
# -----------------------------------------

with digital_arrest:

    section_heading(
        "Digital Arrest Scams",
        "Fake authorities use fear and pressure to demand money or personal information."
    )

    col1, col2 = st.columns(2, gap="large")

    with col1:

        checklist_card(
            "Warning Signs",
            [
                "A claim of a case, FIR, or warrant against you.",
                "Pressure to stay on the call and to tell no one.",
                'A demand for a "verification fee" or "clearance payment".',
                "A request to join a video call to look official."
            ],
            "🚨"
        )

    with col2:

        checklist_card(
            "What You Should Do",
            [
                "End the contact: real agencies do not collect payments over a call or message.",
                "Do not share Aadhaar, bank, card, or OTP details.",
                "Speak to someone you trust and report through an official channel."
            ],
            "🛡️"
        )

    tip_card(
        "The name shown on caller ID can be faked, and a badge on a video call proves nothing."
    )


# -----------------------------------------
# 3. FAKE APPS
# -----------------------------------------

with fake_apps:

    section_heading(
        "Malicious App Lures",
        "Fake apps are spread through links, files, or misleading update prompts."
    )

    col1, col2 = st.columns(2, gap="large")

    with col1:

        checklist_card(
            "Warning Signs",
            [
                "A direct download link to an app file instead of an official store listing.",
                "Instructions to allow installs from unknown sources.",
                "Permissions unrelated to the app's purpose, such as reading SMS.",
                "An update that arrives by message or link."
            ],
            "🚨"
        )

    with col2:

        checklist_card(
            "What You Should Do",
            [
                "Install apps only from the official store, and check the developer name.",
                "Ignore update prompts that arrive by message or link.",
                "Remove an app you installed by mistake and change important passwords."
            ],
            "🛡️"
        )

    tip_card(
        "An app installed from outside the store can read your messages, steal OTPs, or lock your device."
    )


# -----------------------------------------
# 4. SUSPICIOUS URLS
# -----------------------------------------

with bad_urls:

    section_heading(
        "Suspicious URLs",
        "A link can look trustworthy and still lead somewhere harmful."
    )

    col1, col2 = st.columns(2, gap="large")

    with col1:

        checklist_card(
            "Warning Signs",
            [
                "A domain that misspells or imitates a known brand.",
                "A very short link that hides the real destination.",
                "Odd characters or extra symbols inside the address.",
                "Long, confusing subdomains before the real domain.",
                "A sign-in page on a plain http:// address."
            ],
            "🚨"
        )

    with col2:

        checklist_card(
            "What You Should Do",
            [
                "Reach the site through the official app, or type the address yourself.",
                'Read the domain just before the first "/", not the whole address.',
                "Prefer https://, but remember it alone does not prove a site is honest."
            ],
            "🛡️"
        )

    tip_card(
        "SafeClick never opens a link for you. It only reads the address you paste."
    )


# -----------------------------------------
# 5. GOOD HABITS
# -----------------------------------------

with habits:

    section_heading(
        "Good Security Habits",
        "Simple actions that can help protect your digital identity."
    )

    checklist_card(
        "Before You Act",
        [
            "Slow down: urgency is a tactic, not a reason to act.",
            "Verify through a channel you already trust, not one from the message.",
            "Never share OTPs, passwords, or card details to confirm anything.",
            "Tell someone you trust before paying or installing."
        ],
        "🔐"
    )

    checklist_card(
        "If Something Already Went Wrong",
        [
            "Stop contact and change the passwords you shared.",
            "Tell your bank and freeze the card if payment details leaked.",
            "Report it: in India call 1930 or use cybercrime.gov.in."
        ],
        "🚨"
    )

    tip_card(
        "Act quickly if financial information has been exposed. "
        "Contact your bank and report suspected financial fraud."
    )


# -----------------------------------------
# QUICK CHECKLIST
# -----------------------------------------

st.markdown('<hr class="section-line">', unsafe_allow_html=True)

st.markdown(
    """
    <div class="eyebrow">YOUR PERSONAL SECURITY CHECK</div>

    <h2 style="margin-top:8px;">
        Quick Checklist Before You Act
    </h2>

    <p style="color:#91a9bd;">
        Take a moment to check these points before trusting a message or link.
    </p>
    """,
    unsafe_allow_html=True
)

questions = [
    "Is this asking me to act fast? If so, slow down.",
    "Did I verify the sender through a channel I chose?",
    "Am I being asked for an OTP, password, or a payment?",
    "Have I told someone I trust?"
]

for i, question in enumerate(questions):

    with st.container(border=True):

        st.checkbox(
            question,
            key=f"security_check_{i}"
        )


# -----------------------------------------
# LIMITATIONS
# -----------------------------------------

st.markdown('<hr class="section-line">', unsafe_allow_html=True)

st.markdown(
    """
    <div class="eyebrow">IMPORTANT INFORMATION</div>

    <h2 style="margin-top:8px;">
        SafeClick Limitations
    </h2>
    """,
    unsafe_allow_html=True
)

with st.container(border=True):

    st.markdown(
        """
        - These guides cover common patterns; scams are reworded constantly.
        - A low SafeClick score is not proof that the content is safe.
        - SafeClick never opens links or files, so live page behaviour is not checked.
        - SafeClick is an educational aid, not professional security advice.
        """
    )


# -----------------------------------------
# EMERGENCY REPORTING
# -----------------------------------------

st.markdown(
    """
    <div style="
        background:rgba(255,85,85,0.07);
        border:1px solid rgba(255,100,100,0.23);
        border-radius:14px;
        padding:20px;
        margin-top:20px;
    ">

        <div style="font-size:23px;">🚨</div>

        <h3 style="color:#ff8888; margin:8px 0;">
            Need to report cyber fraud?
        </h3>

        <p style="color:#c0cedc; font-size:14px;">
            If you are a victim of financial cyber fraud in India,
            call the national cybercrime helpline.
        </p>

        <div style="
            font-size:28px;
            font-weight:800;
            color:#ff8585;
            letter-spacing:2px;
        ">
            1930
        </div>

        <p style="font-size:13px; color:#a7bacb;">
            Official reporting portal:
            cybercrime.gov.in
        </p>

    </div>
    """,
    unsafe_allow_html=True
)


# -----------------------------------------
# NAVIGATION AND FOOTER
# -----------------------------------------

st.markdown('<hr class="section-line">', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:

    if st.button(
        "← Back to SafeClick",
        use_container_width=True
    ):
        st.switch_page("streamlit_app.py")

with col2:

    if st.button(
        "Reset Checklist",
        use_container_width=True
    ):

        for i in range(4):
            st.session_state[f"security_check_{i}"] = False

        st.rerun()


st.markdown(
    """
    <div class="footer">

        🛡️ SafeClick | Stay Alert. Stay Secure.

        <br><br>

        Educational tool · Always verify before you trust.

    </div>
    """,
    unsafe_allow_html=True
)
