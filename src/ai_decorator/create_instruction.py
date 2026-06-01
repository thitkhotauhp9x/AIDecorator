from langchain_core.messages import SystemMessage, HumanMessage

from ai_decorator.airun import r


@r
def create_instruction(content: str):
    yield HumanMessage(f"""Create AI(the study and development of computer systems that can copy \
intelligent human behaviour) instructions (detailed information on how to do or use something) \
for the following content.

> {content}
""")
