import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ChatService:

    @staticmethod
    def ask(message: str):

        logger.info(f"Received message: {message}")

        if not message:
            raise ValueError("Message cannot be empty.")

        return {
            "response": f"Mock AI: You said '{message}'"
        }