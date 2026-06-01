from langchain_core.messages import HumanMessage

from ai_decorator.airun import r


@r
def create_rule(content: str):
    yield HumanMessage(f"""Create a rule (a statement of what may, must or must not be done \
in a particular situation or when playing a game) for the following content.

> {content}
""")
