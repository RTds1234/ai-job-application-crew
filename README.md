# 🚀 AI Job Application Crew

Paste a resume and a job description. Four AI agents (CrewAI + Groq) return a
skills-match analysis, a tailored summary, a cover letter and 5 interview
questions with model answers.

## Demo Video

https://github.com/user-attachments/assets/8d2ee669-08ba-4fd3-bef7-1ddf8acb2d89



**Live demo:** https://ai-job-application-crew-vgshbk56cavkczp9veejo2.streamlit.app/
*(If the app is asleep, click the wake-up button and wait about 30 seconds.)*

## Features
- 4 specialised agents that pass their results to each other
- Match score and tabs for analysis, cover letter and interview prep
- FastAPI backend with input validation (`src/api.py`)
- 3 pytest tests with the LLM mocked; GitHub Actions runs them on every push
- Dockerfile included

## Architecture
````mermaid
flowchart LR
    U[User] --> S[Streamlit UI]
    S --> C[CrewAI crew]
    C --> A1[Resume Analyzer]
    A1 --> A2[Job Analyst]
    A2 --> A3[Writer]
    A3 --> A4[Interview Coach]
    A1 -.-> G[Groq LLM]
    A2 -.-> G
    A3 -.-> G
    A4 -.-> G
    A4 --> S
````

## Tech stack
Python, CrewAI, Groq (via LiteLLM), Streamlit, FastAPI, Pydantic, pytest,
Docker, GitHub Actions

## Run locally
1. `python -m venv .venv`, then activate it
2. `pip install -r requirements.txt`
3. Create `.env` containing `GROQ_API_KEY=your_key`
4. `streamlit run app.py`
5. Optional: `uvicorn src.api:app` and `python -m pytest -v`

## Challenges and Learnings
- **Provider setup:** CrewAI needed LiteLLM for Groq, and Groq model names
  change often, so I keep the name in one variable.
- **Model prefix:** the model needed the `groq/` prefix plus its own
  `openai/` name. Reading the error message first solved it.
- **AI invents details:** interview answers guessed project steps. I changed
  the prompt to use only resume facts and to add a placeholder when unsure.
- **Git and packaging:** `.venv` was not in `.gitignore`, and Windows-only
  `pywin32` broke Docker and CI. I fixed both.
- **Deployment choice:** I deployed only the Streamlit UI so a visitor never
  waits for a second sleeping server.
- **Next ideas:** PDF upload, GitHub repo reader, full resume tailoring.

## Limitations
AI output can contain mistakes, so review it before applying anywhere.
