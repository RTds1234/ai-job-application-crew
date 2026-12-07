# src/tasks.py - defines the 4 tasks, one per agent
from crewai import Task


def create_tasks(resume_analyzer, job_analyst, writer, coach):
    """Build and return the tasks. {resume} and {job_description}
    are placeholders that get filled in when the crew runs."""
    analyze_resume = Task(
        description="Read this resume and list the skills, work experience, "
                    "internships, projects, education, certifications and "
                    "achievements:\n{resume}",
        expected_output="A structured list with a section for each item found.",
        agent=resume_analyzer,
    )
    analyze_job = Task(
        description="Read this job description, list the required skills, then "
                    "compare them with the resume analysis:\n{job_description}",
        expected_output="Matched skills, missing skills, and a match score out of 100.",
        agent=job_analyst,
        context=[analyze_resume],  # receives the resume analysis
    )
    write_documents = Task(
        description="Write a tailored resume summary (3 sentences) and a "
                    "cover letter (under 250 words). Use only true facts.",
        expected_output="A resume summary and a cover letter.",
        agent=writer,
        context=[analyze_resume, analyze_job],
    )
    prepare_interview = Task(
        description="Write 5 likely interview questions for this job, each "
                    "with a model answer based on the candidate's background.",
        expected_output="5 numbered questions, each followed by a model answer.",
        agent=coach,
        context=[analyze_resume, analyze_job],
    )
    return [analyze_resume, analyze_job, write_documents, prepare_interview]