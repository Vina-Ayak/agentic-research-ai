import re

def split_sections(text: str):
    text = text.lower()

    def find_section(name):
        match = re.search(rf"{name}(.+?)(\n\n|$)", text, re.DOTALL)
        return match.group(1).strip() if match else ""

    return {
        "abstract": find_section("abstract"),
        "method": find_section("method"),
        "results": find_section("result"),
        "conclusion": find_section("conclusion")
    }
