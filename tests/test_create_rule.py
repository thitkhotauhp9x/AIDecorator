from ai_decorator.fs import FS
from ai_decorator.main import r


@r
def create_rule(content: FS):
    yield f"""Please help me create an rule (a statement of what may, must or \
must not be done in a particular situation or when playing a game) for the following content:

{content:xml/content}
"""
