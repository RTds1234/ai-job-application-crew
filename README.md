# AI Job Application Crew

Paste a resume and a job description. Four AI agents (CrewAI + Groq) return a
skills-match analysis, a tailored summary, a cover letter and interview prep.

**Live demo:** https://ai-job-application-crew-vgshbk56cavkczp9veejo2.streamlit.app/
(If the app is asleep, click the wake-up button and wait about 30 seconds.)

## Architecture
```mermaid
flowchart LR
    U[User] --> S[Streamlit UI]
    S --> C[CrewAI crew]
    C --> A1[Resume Analyzer] --> A2[Job Analyst] --> A3[Writer] --> A4[Interview Coach]
    A1 & A2 & A3 & A4 --> G[Groq LLM]
```

## Run locally
1. `python -m venv .venv` and activate it
2. `pip install -r requirements.txt`
3. Create `.env` with `GROQ_API_KEY=your_key`
4. `streamlit run app.py`

## Extras
- `src/api.py`: FastAPI backend (`/health`, `/generate`) with input validation
- `tests/`: 3 pytest tests with the LLM mocked
- GitHub Actions runs the tests on every push; a Dockerfile is included

## Challenges and Learnings
- Add your own notes here (model names retired, Windows-only packages, etc.)