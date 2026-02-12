import json
import re
from clinic_assistant.schema import AnalysisResult


def extract_json_from_text(raw: str) -> dict:
    stripped = raw.strip()

    fence_pattern = re.compile(r"```(?:json)?\s*(.*?)\s*```", re.DOTALL)
    match = fence_pattern.search(stripped)
    if match:
        stripped = match.group(1).strip()

    try:
        return json.loads(stripped)
    except json.JSONDecodeError:
        pass

    brace_match = re.search(r"\{.*\}", stripped, re.DOTALL)
    if brace_match:
        try:
            return json.loads(brace_match.group(0))
        except json.JSONDecodeError:
            pass

    raise ValueError(f"Could not extract valid JSON from LLM response:\n{raw}")


def validate_and_normalize(data: dict) -> AnalysisResult:
    return AnalysisResult(**data)


def process_response(raw_llm_output: str) -> str:
    data = extract_json_from_text(raw_llm_output)
    result = validate_and_normalize(data)
    return result.model_dump_json(indent=2)