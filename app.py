import streamlit as st
from graph.builder import graph
from tools.pdf_generator import generate_pdf

if "history" not in st.session_state:
    st.session_state.history = []

st.set_page_config(
page_title="LangGraph Research Agent",
layout="wide"
)

st.sidebar.title("LangGraph Research Agent")

topic = st.sidebar.text_input(
"Enter Topic",
placeholder="Example: Latest AI Agent Trends 2026"
)

generate = st.sidebar.button("Generate Report")

st.title("LangGraph Research Agent")

st.write(
"Generate research reports, articles, and quality evaluations using LangGraph Agents."
)

if generate:
    if not topic.strip():
        st.warning("Please enter a topic")
    else:
        with st.spinner("Generating Report..."):
            try:
                result = graph.invoke({"topic": topic})
                if not isinstance(result, dict) or "article" not in result or "score" not in result or "research" not in result:
                    raise ValueError("Graph output was incomplete. Please try again.")

                score = int(result["score"])
                pdf_file = generate_pdf(result["article"], score)
                st.session_state.history.append(topic)

                st.success("Report Generated Successfully")

                tab1, tab2, tab3 = st.tabs([
                    "Research Report",
                    "Article",
                    "Quality Score"
                ])

                with tab1:
                    st.write(result["research"])

                with tab2:
                    st.write(result["article"])

                with tab3:
                    score = int(result["score"])
                    st.metric(label="Quality Score", value=score)
                    if score >= 80:
                        st.success("Article Approved")
                    else:
                        st.warning("Article Needs Improvement")

                with open(pdf_file, "rb") as file:
                    st.download_button(
                        label="Download PDF Report",
                        data=file,
                        file_name="research_report.pdf",
                        mime="application/pdf"
                    )
            except Exception as error:
                st.error(f"Report generation failed: {error}")
else:
    st.info("Enter a topic and click Generate Report.")


st.sidebar.subheader("Recent Topics")

for item in st.session_state.history[-5:]:
    st.sidebar.write(item)
