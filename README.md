Customer Feedback AI

A Python-based Customer Feedback API built using FastAPI. This project accepts customer feedback, processes it using a sentiment analysis module, and stores feedback records in a JSON file.

Features

- FastAPI REST API
- Submit customer feedback using the POST endpoint
- Sentiment analysis module
- JSON-based feedback storage
- Health check endpoint
- Docker support

Tech Stack

- Python 3.13
- FastAPI
- Uvicorn
- Docker
- JSON

Project Structure

Customer_Feedback_AI/
│
├── app/
│   └── main.py
│
├── data/
│   └── feedback.json
│
├── models/
│   └── sentiment.py
│
├── test/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .dockerignore
└── README.md

Run Locally

1. Clone the repository.
2. Install dependencies:

pip install -r requirements.txt

3. Start the FastAPI server:

uvicorn app.main:app --reload

4. Open the API documentation:

http://127.0.0.1:8000/docs

Run with Docker

Build the Docker image:

docker build -t customer-feedback-ai .

Run the container:

docker run -p 8000:8000 customer-feedback-ai

Open:

http://localhost:8000/docs

API

- "GET /" – Welcome endpoint
- "GET /health" – Health check
- "POST /feedback" – Submit customer feedback

Author

Hemanathan A