
import streamlit as st

from orchestrator.workflow import run_lexforge


st.set_page_config(
    page_title="LexForge AI",
    page_icon="⚖️",
    layout="wide"
)


def initialize_state():

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "report_counter" not in st.session_state:
        st.session_state.report_counter = 0


def build_report(result):

    return f"""
# LexForge Regulatory Compliance Report

## Requirement Analysis
{result.get("requirements", "")}

## Legal Research
{result.get("legal_research", "")}

## Conflict Detection
{result.get("conflicts", "")}

## Technical Architecture
{result.get("architecture", "")}

## Evidence Validation
{result.get("validation", "")}

## Retrieved Legal Evidence
{result.get("legal_evidence", "")}

## Jurisdiction
{result.get("jurisdiction", "India")}

## Industry
{result.get("industry", "General")}

---
LexForge generates compliance-engineering drafts and
technical recommendations. Its outputs do not constitute
formal legal advice or legal counsel.
"""


def display_report(result):

    tabs = st.tabs([
        "Requirements",
        "Legal Research",
        "Conflict Detection",
        "Architecture",
        "Evidence Validation",
        "Legal Evidence",
        "Amendment Simulation",
        "Jurisdiction Comparison"
    ])

    sections = [
        "requirements",
        "legal_research",
        "conflicts",
        "architecture",
        "validation",
        "legal_evidence"
    ]

    for tab, section in zip(tabs[:6], sections):

        with tab:
            st.markdown(result.get(section, "No information available."))

    with tabs[6]:

        st.subheader("Regulatory Amendment Simulator")

        st.info(
            "Simulation interface: enter a proposed regulatory change "
            "to define a future analysis scenario. The amendment-impact "
            "analysis engine is not yet connected."
        )

        st.text_area(
            "Proposed regulatory amendment",
            placeholder="Describe the proposed change...",
            key=f"amendment_{result.get('report_id')}"
        )

        st.caption(
            "A proposed amendment must be treated as hypothetical, "
            "not as enacted law."
        )

    with tabs[7]:

        st.subheader("Cross-Jurisdiction Comparison")

        st.info(
            "The current legal evidence database supports India. "
            "Additional jurisdiction-specific legal documents and "
            "comparison logic are required before this analysis can run."
        )

        st.write("Jurisdictions available in the current prototype:")

        st.markdown("- India")

        st.write("Future comparison targets:")

        st.markdown("- United Kingdom")
        st.markdown("- California, USA")

    st.download_button(
        "Download Compliance Report",
        data=build_report(result),
        file_name="LexForge_Compliance_Report.md",
        mime="text/markdown",
        key=f"download_{result.get('report_id')}"
    )


def main():

    initialize_state()

    # Sidebar
    with st.sidebar:

        st.title("⚖️ LexForge")

        st.caption("AI Regulatory Compliance Assistant")

        st.divider()

        st.subheader("Analysis Settings")

        jurisdiction = st.selectbox(
            "Jurisdiction",
            ["India"]
        )

        industry = st.selectbox(
            "Industry",
            [
                "General / Cross-industry",
                "E-commerce"
            ]
        )

        st.divider()

        if st.button("＋ New Chat", use_container_width=True):

            st.session_state.messages = []
            st.rerun()

        st.divider()

        st.subheader("Capabilities")

        capabilities = [
            "Legal Research",
            "Conflict Detection",
            "Technical Architecture",
            "Evidence Validation",
            "Amendment Simulation",
            "Compliance Reports",
            "Jurisdiction Comparison"
        ]

        for capability in capabilities:
            st.markdown(f"✓ {capability}")

        st.divider()

        st.caption("LexForge AI")
        st.caption("Regulatory intelligence for software systems")

    # Main area
    st.title("⚖️ LexForge")

    st.caption(
        "Analyze regulatory requirements. Detect potential conflicts. "
        "Design compliance-ready software."
    )

    st.divider()

    # Welcome screen
    if not st.session_state.messages:

        st.markdown("## What are you planning to build?")

        st.write(
            "Describe your software application or feature. "
            "LexForge will analyze its requirements and generate "
            "a structured regulatory compliance report."
        )

        st.markdown("### Core capabilities")

        col1, col2, col3 = st.columns(3)

        with col1:
            with st.container(border=True):
                st.subheader("⚖️ Legal Research")
                st.caption(
                    "Retrieve relevant laws, regulations, sections "
                    "and legal evidence."
                )

        with col2:
            with st.container(border=True):
                st.subheader("🔍 Conflict Detection")
                st.caption(
                    "Identify potential conflicts between "
                    "applicable regulatory obligations."
                )

        with col3:
            with st.container(border=True):
                st.subheader("🏗️ Technical Architecture")
                st.caption(
                    "Recommend technical controls and "
                    "compliance-oriented architecture."
                )

        col4, col5, col6 = st.columns(3)

        with col4:
            with st.container(border=True):
                st.subheader("🛡️ Evidence Validation")
                st.caption(
                    "Review citations, evidence and unsupported claims."
                )

        with col5:
            with st.container(border=True):
                st.subheader("🔄 Amendment Simulation")
                st.caption(
                    "Explore how proposed regulatory changes "
                    "could affect software requirements."
                )

        with col6:
            with st.container(border=True):
                st.subheader("🌐 Jurisdiction Comparison")
                st.caption(
                    "Compare regulatory obligations across jurisdictions."
                )

        st.markdown("### Try an example")

        examples = [
            "Build an e-commerce marketplace where customers can view seller details, purchase products, see the full price breakdown and request refunds.",
            "Create an online shopping platform that displays product prices, delivery charges and taxes.",
            "Analyze the regulatory requirements for storing customer personal information."
        ]

        for index, example in enumerate(examples):

            if st.button(
                example,
                key=f"example_{index}",
                use_container_width=True
            ):

                st.session_state.pending_prompt = example
                st.rerun()

    # Conversation history
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("result"):
                display_report(message["result"])

    # Chat input
    pending_prompt = st.session_state.pop(
        "pending_prompt",
        None
    )

    user_input = st.chat_input(
        "Describe your software feature or ask a regulatory question..."
    )

    prompt = pending_prompt or user_input

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner(
                "LexForge agents are researching and analyzing..."
            ):

                try:

                    selected_industry = (
                        None
                        if industry == "General / Cross-industry"
                        else industry
                    )

                    result = run_lexforge(
                        prompt,
                        industry=selected_industry
                    )

                    result["industry"] = industry
                    result["jurisdiction"] = jurisdiction

                    st.session_state.report_counter += 1

                    result["report_id"] = (
                        st.session_state.report_counter
                    )

                    response = (
                        "Your regulatory compliance analysis is ready. "
                        "Review the sections below for the findings, "
                        "evidence and technical recommendations."
                    )

                    st.markdown(response)

                    display_report(result)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response,
                        "result": result
                    })

                except Exception as error:

                    error_message = (
                        f"Analysis failed: {error}"
                    )

                    st.error(error_message)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": error_message
                    })


if __name__ == "__main__":
    main()
