import asyncio

from app.models.resume import Resume
from app.services.structured_output import StructuredOutputService


async def main():

    extractor = StructuredOutputService()

    resume_text = """
    Prem V. Yadav

    Email:
    yadavprem1375@gmail.com

    Skills:
    Python
    FastAPI
    React
    PostgreSQL
    Docker

    Experience

    Backend Developer
    GrindUp
    Jan 2025 - Present

    Full Stack Developer
    Verified India
    Jun 2024 - Dec 2024
    """

    result = await extractor.extract(
        provider="openai",
        model="gpt-4.1-mini",
        text=resume_text,
        schema=Resume,
    )

    print(result)


if __name__ == "__main__":
    asyncio.run(main())