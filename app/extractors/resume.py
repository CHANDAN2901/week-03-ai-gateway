from app.models.resume import Resume


def build_resume_prompt(text: str) -> str:
    return f"""
Extract the following resume into this schema.

Schema:

{Resume.model_json_schema()}

Resume:

{text}

Return ONLY valid JSON.
"""