
"""Centralized visual theme for SafeClick."""

APP_TITLE = "SafeClick"
APP_TAGLINE = "Your intelligent shield against digital threats."

CATEGORY_STYLES = {
    "low": {
        "label": "Low",
        "color": "green",
        "icon": ":material/check_circle:",
        "message": "Few risk signals detected. This does not guarantee the content is safe.",
    },
    "medium": {
        "label": "Medium",
        "color": "yellow",
        "icon": ":material/warning:",
        "message": "Suspicious signals found. Verify through a trusted channel.",
    },
    "high": {
        "label": "High",
        "color": "orange",
        "icon": ":material/warning:",
        "message": "Strong warning signs detected. Do not act before verifying.",
    },
    "critical": {
        "label": "Critical",
        "color": "red",
        "icon": ":material/dangerous:",
        "message": "A strong scam pattern was detected. Do not click, pay, install, or reply.",
    },
}


def style_for(category: str) -> dict:
    return CATEGORY_STYLES.get(
        str(category).lower(),
        CATEGORY_STYLES["low"]
    )


CUSTOM_CSS = """
<style>

/* Main application */
.stApp {
    background:
        radial-gradient(ellipse at 15% 0%, rgba(0, 210, 190, 0.09), transparent 38%),
        radial-gradient(ellipse at 90% 15%, rgba(0, 120, 255, 0.08), transparent 35%),
        #080f1b;
    color: #e6f1ff;
    font-family: 'Inter', 'Segoe UI', sans-serif;
}

/* Main content */
.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Remove default header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Headings */
h1, h2, h3 {
    color: #ecf7ff !important;
    letter-spacing: -0.5px;
}

p, li, label {
    color: #b6c8dc;
}

/* Main title */
.hero-title {
    font-size: 43px;
    font-weight: 800;
    letter-spacing: -2px;
    color: #f1faff;
    margin: 0;
}

.hero-title span {
    color: #00e5c3;
}

.hero-subtitle {
    color: #8da5bc;
    font-size: 15px;
    margin-top: 7px;
}

/* Brand icon */
.brand-icon {
    width: 54px;
    height: 54px;
    border-radius: 16px;
    background: linear-gradient(135deg, #063e49, #075b67);
    border: 1px solid rgba(0, 229, 195, 0.4);
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 27px;
    box-shadow: 0 0 25px rgba(0, 229, 195, 0.12);
}

/* Status badge */
.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 8px 14px;
    border-radius: 30px;
    border: 1px solid rgba(0, 229, 195, 0.25);
    background: rgba(0, 229, 195, 0.07);
    color: #00e5c3;
    font-size: 12px;
    font-weight: 600;
}

.status-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #00e5a0;
    box-shadow: 0 0 10px #00e5a0;
}

/* Section divider */
.section-line {
    border: none;
    border-top: 1px solid rgba(140, 170, 200, 0.13);
    margin: 25px 0;
}

/* Cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(17, 30, 47, 0.78);
    border: 1px solid rgba(110, 150, 180, 0.17) !important;
    border-radius: 16px !important;
}

/* Metrics */
div[data-testid="stMetric"] {
    background: rgba(0, 229, 195, 0.035);
    border: 1px solid rgba(0, 229, 195, 0.13);
    padding: 16px;
    border-radius: 13px;
}

div[data-testid="stMetricLabel"] {
    color: #91a9bd !important;
}

div[data-testid="stMetricValue"] {
    color: #00e5c3 !important;
    font-weight: 800;
}

/* Chat messages */
div[data-testid="stChatMessage"] {
    background: rgba(17, 30, 47, 0.65);
    border: 1px solid rgba(110, 150, 180, 0.13);
    border-radius: 16px;
    padding: 18px;
    margin-bottom: 12px;
}

/* Chat input */
div[data-testid="stChatInput"] {
    background: #101d2c;
    border: 1px solid rgba(0, 229, 195, 0.28);
    border-radius: 16px;
}

div[data-testid="stChatInput"] textarea {
    color: #eaf6ff !important;
}

div[data-testid="stChatInput"]:focus-within {
    border-color: #00e5c3;
    box-shadow: 0 0 15px rgba(0, 229, 195, 0.12);
}

/* Buttons */
.stButton button {
    background: rgba(0, 229, 195, 0.08);
    color: #00e5c3;
    border: 1px solid rgba(0, 229, 195, 0.3);
    border-radius: 10px;
    transition: all 0.2s ease;
}

.stButton button:hover {
    background: rgba(0, 229, 195, 0.17);
    border-color: #00e5c3;
    color: #ffffff;
}

/* Alerts */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Captions */
.stCaption, small {
    color: #7891a9 !important;
}

/* Footer */
.footer {
    text-align: center;
    color: #627b91;
    font-size: 12px;
    padding: 20px 0 5px;
}

/* Small labels */
.eyebrow {
    color: #00d9bd;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

/* Result headings */
.result-heading {
    color: #e9f6ff;
    font-size: 17px;
    font-weight: 700;
    margin: 18px 0 12px 0;
}

/* Risk badge (HTML replacement for st.badge, which needs Streamlit >= 1.45) */
.risk-badge {
    display: inline-block;
    padding: 3px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.4px;
    border: 1px solid transparent;
    margin-bottom: 6px;
}

.risk-badge.risk-green {
    color: #00e5a0;
    background: rgba(0, 229, 160, 0.10);
    border-color: rgba(0, 229, 160, 0.35);
}

.risk-badge.risk-yellow {
    color: #ffd34d;
    background: rgba(255, 211, 77, 0.10);
    border-color: rgba(255, 211, 77, 0.35);
}

.risk-badge.risk-orange {
    color: #ff9f45;
    background: rgba(255, 159, 69, 0.10);
    border-color: rgba(255, 159, 69, 0.35);
}

.risk-badge.risk-red {
    color: #ff6b6b;
    background: rgba(255, 107, 107, 0.10);
    border-color: rgba(255, 107, 107, 0.35);
}

/* Home hero title: real st.title styled to match the previous hero design */
.st-key-home-hero h1 {
    font-size: 43px;
    font-weight: 800;
    letter-spacing: -2px;
    line-height: 1.1;
    margin: 0;
    padding: 0;
    background: linear-gradient(90deg, #f1faff 42%, #00e5c3 100%);
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Mobile */
@media (max-width: 700px) {
    .hero-title,
    .st-key-home-hero h1 {
        font-size: 34px;
    }

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}

</style>
"""


def apply_theme(st):
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
