# AeroAspire Chatbot API

AeroAspire Chatbot API is a Flask RESTX application that provides a RESTful chatbot interface. The project is designed using a modular architecture and will integrate LangChain with OpenAI for AI-powered responses.

## Features

- Flask REST API
- Swagger UI Documentation
- RESTX Namespace Architecture
- Mock Chatbot Service
- Request Validation
- JSON Responses
- Modular Project Structure

## Project Structure

```
AeroAspire-API/
│
├── app.py
├── config.py
├── chatbot.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── resources/
│   └── chat.py
│
├── services/
│   └── chat_service.py
│
├── knowledge/
│   └── aeroaspire.md
│
└── models/
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

Windows

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python app.py
```

## Swagger UI

Open:

```
http://127.0.0.1:5000/
```

## API Endpoint

### POST /chat/

Request

```json
{
    "message": "Hello"
}
```

Response

```json
{
    "response": "Mock AI: You said 'Hello'"
}
```

## Future Improvements

- OpenAI Integration
- LangChain Support
- WhatsApp Integration
- Conversation Memory
- Session Management