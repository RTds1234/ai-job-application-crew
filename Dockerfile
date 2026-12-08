# Dockerfile - packages the Streamlit app 
FROM python:3.11-slim

WORKDIR /app

# Copy requirements first so Docker can cache the install step
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the project (.dockerignore keeps secrets out)
COPY . .

EXPOSE 8501

# Run the UI; 0.0.0.0 makes it reachable from outside the container
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]