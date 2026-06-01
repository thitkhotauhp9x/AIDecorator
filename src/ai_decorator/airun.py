import copy
import functools
import os
import textwrap
from typing import Callable, Iterable

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AnyMessage, HumanMessage, BaseMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv
from pydantic import SecretStr


def run[**P](
    chat_model: BaseChatModel,
) -> Callable[[Callable[P, Iterable[AnyMessage]]], Callable[P, str]]:

    def decorator(func: Callable[P, Iterable[AnyMessage]]) -> Callable[P, str]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> str:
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
            llm = chat_model | StrOutputParser()
            return llm.invoke(formatted_messages)

        return wrapper

    return decorator


# Load variables from .env into the environment
load_dotenv()

r = run(
    chat_model=ChatOpenAI(
        model="gpt-4o-mini", api_key=SecretStr(os.environ["OPENAI_API_KEY"])
    )
)
