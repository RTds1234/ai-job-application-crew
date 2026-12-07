# src/agents.py - defines the 4 AI agents
from dotenv import load_dotenv
from crewai import Agent, LLM

load_dotenv()  # reads GROQ_API_KEY from the .env file

# Use the exact model name that worked for you in Step 1
MODEL_NAME = "groq/openai/gpt-oss-120b"


def create_agents():
    """Build and return the 4 agents."""
    llm = LLM(model=MODEL_NAME)  # one shared connection to Groq

    resume_analyzer = Agent(
        role="Resume Analyzer",
        goal="Extract skills, experience, internships, projects and education from a resume",
        backstory="You are a recruiter who reads resumes carefully.",
        llm=llm,
    )
    job_analyst = Agent(
        role="Job Analyst",
        goal="Find what a job requires and compare it with the candidate",
        backstory="You are a hiring manager who knows what employers want.",
        llm=llm,
    )
    writer = Agent(
        role="Resume and Cover Letter Writer",
        goal="Write a tailored resume summary and cover letter",
        backstory="You are a professional career writer. You never invent facts.",
        llm=llm,
    )
    coach = Agent(
        role="Interview Coach",
        goal="Prepare the candidate with likely interview questions and answers",
        backstory="You are a senior interviewer who coaches candidates.",
        llm=llm,
    )
    return resume_analyzer, job_analyst, writer, coach