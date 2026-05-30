from langchain_core.output_parsers import BaseOutputParser
from markdown_it import MarkdownIt
from typing_extensions import override


class BlockCodeOutputParser(BaseOutputParser):
    def __init__(self, lang: str, index: int = -1) -> None:
        super().__init__()
        self._index: int = index
        self._lang = lang

    def parse(self, text: str) -> str | None:
        markdown = MarkdownIt()
        tokens = markdown.parse(text)
        code_blocks = [
            tok.content
            for tok in tokens
            if tok.type == "fence" and tok.info.strip() == self._lang
        ]

        return code_blocks[self._index] if code_blocks else None

    @override
    def get_format_instructions(self) -> str:
        return f"""The output must be a Markdown code block using the "{self._lang}" language.

Format:
```mermaid
[Your mermaid diagram here]
```
"""
