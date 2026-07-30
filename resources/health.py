from flask_restx import Namespace, Resource

api = Namespace("health", description="Health Check")


@api.route("/")
class Health(Resource):

    def get(self):
        return {
            "status": "UP",
            "service": "AeroAspire Chatbot API"
        }