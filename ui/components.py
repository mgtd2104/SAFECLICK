
"""Reusable visual components for SafeClick."""

from typing import Any
import streamlit as st

from theme import style_for

# Emoji equivalent of the theme's material icons, for the HTML risk badge.
_BADGE_ICONS = {"green": "✅", "yellow": "⚠️", "orange": "⚠️", "red": "🚨"}


def score_card(result: dict[str, Any]) -> None:
    """Display the overall risk score."""

    style = style_for(result.get("category", "low"))
    score = int(result.get("score", 0))

    with st.container(border=True):

        score_col, info_col = st.columns([1, 2.5], vertical_alignment="center")

        with score_col:
            st.metric("RISK SCORE", f"{score}/100")

        with info_col:
            # st.badge requires Streamlit >= 1.45; render an equivalent pill.
            st.markdown(
                f'<span class="risk-badge risk-{style["color"]}">'
                f'{_BADGE_ICONS.get(style["color"], "")} {style["label"]} Risk'
                f'</span>',
                unsafe_allow_html=True,
            )

            st.markdown(style["message"])

            st.caption(
                "A low score does not guarantee that content is safe."
            )


def indicator_card(indicator: dict[str, Any]) -> None:
    """Display an individual threat indicator."""

    with st.container(border=True):

        title_col, score_col = st.columns([4, 1])

        with title_col:
            st.markdown(
                f"**{indicator.get('title', 'Security Indicator')}**"
            )

            st.caption(
                f"Category: {indicator.get('family', 'Unknown')}"
            )

        with score_col:
            st.markdown(
                f"**+{indicator.get('contribution', 0)}**"
            )

        if indicator.get("evidence"):
            st.markdown(
                f"**Evidence:** {indicator['evidence']}"
            )

        if indicator.get("explanation"):
            st.caption(indicator["explanation"])


def recommendations_list(recommendations: list[str]) -> None:
    """Display recommended security actions."""

    if not recommendations:
        st.caption("No specific actions were returned.")
        return

    for item in recommendations:
        with st.container(border=True):
            st.markdown(f"🛡️ {item}")


def render_analysis_inline(result: dict[str, Any]) -> None:
    """Render the complete analysis."""

    st.markdown(
        '<div class="result-heading">◈ Security Assessment</div>',
        unsafe_allow_html=True
    )

    score_card(result)

    st.markdown(
        '<div class="result-heading">⌁ Threat Indicators</div>',
        unsafe_allow_html=True
    )

    indicators = result.get("indicators") or []

    if indicators:
        for indicator in indicators:
            indicator_card(indicator)
    else:
        st.info(
            "No individual risk indicators were detected.",
            icon=":material/info:"
        )

    st.markdown(
        '<div class="result-heading">✦ Recommended Actions</div>',
        unsafe_allow_html=True
    )

    recommendations_list(
        result.get("recommendations") or []
    )

    metadata = result.get("metadata") or {}

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.caption(
            f"Detector: {metadata.get('detector_version', 'unknown')}"
        )

    with col2:
        st.caption(
            "External check: "
            + (
                "Yes"
                if metadata.get("external_check_used")
                else "No"
            )
        )


def result_panel(result: dict[str, Any]) -> None:
    """Render a full analysis result panel."""

    render_analysis_inline(result)
