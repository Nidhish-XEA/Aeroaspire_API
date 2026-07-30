from flask_restx import Namespace, Resource, fields

from services.chat_service import ChatService

# Create namespace
api = Namespace("chat", description="Chatbot Operations")

# Request model
chat_request = api.model(
    "ChatRequest",
    {
        "message": fields.String(
            required=True,
            description="User message"
        )
    }
)

# Response model
chat_response = api.model(
    "ChatResponse",
    {
        "response": fields.String(
            description="AI response"
        )
    }
)


@api.route("/")
class Chat(Resource):
    @api.doc(
    description="Send a message to the AeroAspire chatbot",
    responses={
        200: "Success",
        400: "Bad Request",
        500: "Internal Server Error"
    }
)
    @api.expect(chat_request)
    @api.marshal_with(chat_response, code=200)
    @api.response(400, "Bad Request")
    @api.response(500, "Internal Server Error")
    def post(self):
        """
        Send a message to the chatbot
        """

        try:
            data = api.payload

            if not data or "message" not in data:
                api.abort(400, "Message field is required.")

            message = data["message"].strip()

            return ChatService.ask(message), 200

        except ValueError as e:
            api.abort(400, str(e))

        except Exception:
            api.abort(500, "Internal Server Error")