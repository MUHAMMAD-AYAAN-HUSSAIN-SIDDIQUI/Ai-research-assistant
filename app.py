
import streamlit as st

from research import search_web
from agents import (
    research_agent,
    analysis_agent,
    fact_checker,
    report_writer
)
from report_generator import generate_pdf

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔬",
    layout="wide"
)

st.title("🔬 AI Research Assistant")
st.caption("Multi-Agent Research and Report Generation System")

topic = st.text_input(
    "Enter your research topic",
    placeholder="Example: Impact of Artificial Intelligence on Education"
)

if st.button("Start Research", type="primary"):

    if not topic.strip():
        st.warning("Please enter a research topic.")

    else:
        try:
            with st.spinner("Searching the web..."):
                sources = search_web(topic)

            if not sources:
                st.error("No research sources were found.")
                st.stop()

            with st.spinner("Research Agent is working..."):
                research = research_agent(topic, sources)

            with st.spinner("Analysis Agent is working..."):
                analysis = analysis_agent(research)

            with st.spinner("Fact Checker is working..."):
                verification = fact_checker(
                    research,
                    analysis
                )

            with st.spinner("Writing your research report..."):
                report = report_writer(
                    topic,
                    research,
                    analysis,
                    verification
                )

            st.success("Research completed!")

            st.subheader("Research Findings")
            st.write(research)

            st.subheader("Analysis")
            st.write(analysis)

            st.subheader("Fact Checking")
            st.write(verification)

            st.subheader("Final Research Report")
            st.markdown(report)

            st.subheader("Research Sources")

            for source in sources:
                st.markdown(
                    f"- [{source['title']}]({source['url']})"
                )

            pdf_file = generate_pdf(topic, report)

            with open(pdf_file, "rb") as file:
                st.download_button(
                    "Download Research Report (PDF)",
                    data=file,
                    file_name="research_report.pdf",
                    mime="application/pdf"
                )

        except Exception as error:
            st.error(f"An error occurred: {error}")
