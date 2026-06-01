from ai_decorator.fs import FS
from ai_decorator.main import r
from rich.console import Console
from rich.markdown import Markdown


@r
def create_instruction(content: FS):
    yield f"""Please help me create an instruction (detailed information on how to do or use something) \
for the following content:

{content:xml/content}
"""


def test_create_instruction():
    result = create_instruction(
        FS("Phân biệt 2 từ tiếng anh theo các mục từ loại, ý nghĩa, nguồn gốc, ...")
    )
    console = Console(force_terminal=True)
    console.print(Markdown(result.content))
