

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY is missing from .env")

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.2,
    google_api_key=api_key
)


def run_agent(instructions, content):

    prompt = ChatPromptTemplate.from_messages([
        ("system", instructions),
        ("human", "{content}")
    ])

    chain = prompt | llm

    response = chain.invoke({
        "content": content
    })

    return response.content


def research_agent(topic, sources):

    return run_agent(
        "Extract important information from the supplied research sources. Preserve source URLs and distinguish facts from opinions.",
        str({
            "topic": topic,
            "sources": sources
        })
    )


def analysis_agent(research):

    return run_agent(
        "Analyze the research. Identify major findings, patterns, agreements and disagreements. Do not invent facts.",
        research
    )


def fact_checker(research, analysis):

    return run_agent(
        "Check whether the analysis is supported by the supplied research. Identify unsupported claims, missing evidence and conflicting information. Do not claim independent verification unless evidence is available.",
        str({
            "research": research,
            "analysis": analysis
        })
    )


def report_writer(topic, research, analysis, verification):

    return run_agent(
        "Create a professional research report with an introduction, findings, analysis, limitations and conclusion. Include source URLs supplied in the research. Do not invent citations.",
        str({
            "topic": topic,
            "research": research,
            "analysis": analysis,
            "verification": verification
        })
    )
