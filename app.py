from flask import Flask
from flask_restx import Api
from resources.health import api as health_ns
from resources.chat import api as chat_ns

app = Flask(__name__)

api = Api(
    app,
    version="1.0",
    title="AeroAspire Chatbot API",
    description="REST API using Flask RESTX and LangChain",
    doc="/"
)

api.add_namespace(chat_ns)
api.add_namespace(health_ns)
if __name__ == "__main__":
    app.run(debug=True)