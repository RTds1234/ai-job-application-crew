# test_groq.py - checks that our Groq key and model work
import os
from dotenv import load_dotenv
from crewai import LLM

# Load GROQ_API_KEY from the .env file into the environment
load_dotenv()

# Stop early with a clear message if the key is missing
if not os.getenv("GROQ_API_KEY"):
    raise SystemExit("GROQ_API_KEY not found. Check your .env file.")

# Format is "groq/<model-name>". Paste a current name from the Groq console.
MODEL_NAME = "groq/openai/gpt-oss-120b"

llm = LLM(model=MODEL_NAME)

# Send one simple message and print the reply
reply = llm.call("Say hello in one short sentence.")
print(reply)