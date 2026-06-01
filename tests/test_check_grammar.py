from typing import Iterable

from langchain_core.messages import AnyMessage

from ai_decorator.fs import FS
from ai_decorator.main import r

from dotenv import load_dotenv

# Load variables from .env into the environment
load_dotenv()


@r
def check_grammar(content: FS) -> Iterable[AnyMessage | str]:
    yield f"""Please help me check the grammar of the following content:
{content:xml/content}
"""
