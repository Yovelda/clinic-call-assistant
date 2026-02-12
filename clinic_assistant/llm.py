import os
from dotenv import load_dotenv
from openai import OpenAI
from clinic_assistant.prompt import SYSTEM_PROMPT, build_user_prompt

load_dotenv()


def call_llm(transcript: str) -> str:
    api_key = (
        os.environ.get("OPENAI_API_KEY")
        or os.environ.get("AI_INTEGRATIONS_OPENAI_API_KEY")
    )
    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY environment variable is not set. "
            "Set it in your shell or in a .env file."
        )

    base_url = (
        os.environ.get("OPENAI_BASE_URL")
        or os.environ.get("AI_INTEGRATIONS_OPENAI_BASE_URL")
        or "https://api.openai.com/v1"
    )

    client = OpenAI(api_key=api_key, base_url=base_url)

    response = client.chat.completions.create(
        model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_user_prompt(transcript)},
        ],
        temperature=0.0,
    )

    return response.choices[0].message.content or ""
