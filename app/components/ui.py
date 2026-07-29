import streamlit as st


def hero(title, subtitle):
    """Large hero section"""

    st.markdown(
        f"""
        <div class="hero-container">

            <h1>{title}</h1>

            <p>{subtitle}</p>

        </div>
        """,
        unsafe_allow_html=True,
    )


def section_title(title):
    """Section Heading"""

    st.markdown(
        f"""
        <div class="section-title">

        <h2>{title}</h2>

        </div>
        """,
        unsafe_allow_html=True,
    )


def info_card(icon, title, description):
    """Feature Card"""

    st.markdown(
        f"""
        <div class="feature-card">

            <div class="feature-icon">
                {icon}
            </div>

            <h3>{title}</h3>

            <p>{description}</p>

        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_card(title, value, icon):
    """Metric Card"""

    st.markdown(
        f"""
        <div class="metric-card">

            <div class="metric-icon">
                {icon}
            </div>

            <h2>{value}</h2>

            <h4>{title}</h4>

        </div>
        """,
        unsafe_allow_html=True,
    )