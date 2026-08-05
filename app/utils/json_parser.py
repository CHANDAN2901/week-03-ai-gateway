import json
import re


def parse_json(text: str):

    text = text.strip()

    # Remove ```json fences
    text = re.sub(r"^```json", "", text, flags=re.MULTILINE)
    text = re.sub(r"^```", "", text, flags=re.MULTILINE)
    text = text.replace("```", "")

    return json.loads(text.strip())