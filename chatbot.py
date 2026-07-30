from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

from config import OPENAI_API_KEY, MODEL_NAME


def get_chatbot():
    return ChatOpenAI(
        api_key=OPENAI_API_KEY,
        model=MODEL_NAME,
        temperature=0.3
    )


def ask_chatbot(message: str):
    llm = get_chatbot()

    response = llm.invoke(
        [
            HumanMessage(content=message)
        ]
    )

    return response.content