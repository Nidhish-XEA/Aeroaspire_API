import logging

from chatbot import ask_chatbot

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ChatService:

    @staticmethod
    def ask(message: str):

        logger.info(f"Received message: {message}")

        if not message or not message.strip():
            raise ValueError("Message cannot be empty.")

        message = message.strip()

        try:
            logger.info("Sending request to AeroAspire AI...")

            response = ask_chatbot(message)

            logger.info("Response generated successfully.")

            return {
                "response": response
            }

        except Exception:
            logger.exception("Error while generating response")

            return {
                "response": (
                    "Sorry, I'm unable to process your request at the moment. "
                    "Please try again later."
                )
            }