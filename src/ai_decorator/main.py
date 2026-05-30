import copy
import functools
import os
import textwrap
from typing import Callable, Iterable

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AnyMessage, AIMessage, HumanMessage, BaseMessage
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv


def run[**P](chat_model: BaseChatModel):
    def decorator(func: Callable[P, Iterable[AnyMessage]]):
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> AIMessage:
            messages = func(*args, **kwargs)
            formatted_messages: list[AnyMessage] = []
            for message in messages:
                if isinstance(message, BaseMessage):
                    copied_message = copy.deepcopy(message)
                    content = copied_message.content
                    if isinstance(content, str):
                        content = textwrap.dedent(content.strip())
                    copied_message.content = content
                    formatted_messages.append(copied_message)
                elif isinstance(message, str):
                    formatted_messages.append(HumanMessage(message))
            return chat_model.invoke(formatted_messages)

        return wrapper

    return decorator

# Load variables from .env into the environment
load_dotenv()

# Access them like any other environment variable
api_key = os.getenv("OPENAI_API_KEY")


r = run(chat_model=ChatOpenAI(model="gpt-4o-mini", api_key=api_key))
