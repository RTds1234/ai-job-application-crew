# src/crew.py - builds the crew and runs it
from crewai import Crew, Process
from src.agents import create_agents
from src.tasks import create_tasks


def run_crew(resume: str, job_description: str) -> dict:
    """Run the 4 agent crew and return the results as a dictionary."""
    resume_analyzer, job_analyst, writer, coach = create_agents()
    tasks= create_tasks(resume_analyzer, job_analyst,writer,coach)
    crew = Crew(
        agents=[resume_analyzer, job_analyst, writer, coach],
        tasks=tasks,
        process=Process.sequential, # tasks run one after another
        verbose=True,               # print progress in the terminal
    )
    
    # the inputs fill {resume} and {job_description} in  tasks.py
    results= crew.kickoff(inputs={"resume": resume, "job_description": job_description})
    
    outputs = results.tasks_output  # one output per task, in order
    return {
        "skills_match": outputs[1].raw,
        "documents": outputs[2].raw,
        "interview_prep": outputs[3].raw,
    }
    
if __name__ == "__main__":
    # Sample input for testing from the terminal
    sample_resume = (
        "Ronak Tailor. Skills: Python, SQL, basic machine learning. "
        "Internship: Data Analyst Intern at ABC Pvt Ltd (3 months). "
        "Project: Sales dashboard using Pandas. Education: B.Tech CSE."
    )
    sample_job = (
        "Junior AI Engineer. Required: Python, machine learning basics, "
        "APIs, Git, and good communication."
    )
    output = run_crew(sample_resume, sample_job)
    for title, text in output.items():
        print(f"\n===== {title.upper()} =====\n{text}")