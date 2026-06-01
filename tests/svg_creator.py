from pathlib import Path

from langchain_core.messages import HumanMessage

from ai_decorator.block_code_output_parser import BlockCodeOutputParser
from ai_decorator.fs import FS
from ai_decorator.main import r


class SvgCreator:
    def __init__(self):
        pass

    @r
    def create(self, prompt: str, output_parser: BlockCodeOutputParser):
        yield HumanMessage(f"""Create a svg file for the content
{FS(prompt):xml/content}

Each word is a rectangle.
Has edge between words.
Chữ phaỉ được căn giữa ở trong rectangle.
{output_parser.get_format_instructions()}
""")


def main():
    output_parsers = BlockCodeOutputParser(lang="svg")
    result = SvgCreator().create(
        prompt="""
The + adj + S + V, the + adj + S + V
""",
        output_parser=output_parsers,
    )
    svg = output_parsers.invoke(result)
    Path("output.svg").write_text(svg.strip())


if __name__ == "__main__":
    main()
