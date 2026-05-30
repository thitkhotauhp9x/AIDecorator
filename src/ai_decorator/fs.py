import re
from xml.etree import ElementTree as ET


class FS:
    def __init__(self, content: str):
        self._content = content

    def __format__(self, format_spec):
        matching_result = re.compile(r"xml/(\w+)").match(format_spec)
        if matching_result:
            tag_name = matching_result.group(1)
            if tag_name and isinstance(tag_name, str):
                element = ET.Element(tag_name)
                element.text = self._content
                return ET.tostring(element, encoding="unicode")
        return self._content
