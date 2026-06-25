import os
import json
import logging
from openai import OpenAI
from utils.prompts import SYSTEM_PROMPT, get_user_prompt

logger = logging.getLogger(__name__)

def generate_quiz(content: str, num_questions: int, difficulty: str) -> list[dict]:
    """Generate quiz questions using an OpenAI-compatible LLM."""
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise EnvironmentError("API key not found. Set OPENROUTER_API_KEY in .env")

    base_url = os.getenv("LLM_BASE_URL", "https://openrouter.ai/api/v1")
    model = os.getenv("LLM_MODEL", "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free")

    client = OpenAI(api_key=api_key, base_url=base_url)

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": get_user_prompt(content, num_questions, difficulty)}
            ],
            temperature=0.7,
            response_format={"type": "json_object"}
        )
        
        raw_json = response.choices[0].message.content.strip()
        
        # Clean potential markdown wrappers
        if raw_json.startswith("```json"):
            raw_json = raw_json.replace("```json", "").replace("```", "").strip()
        elif raw_json.startswith("```"):
            raw_json = raw_json.replace("```", "").strip()
            
        parsed = json.loads(raw_json)
        questions = parsed.get("questions", [])
        
        if not questions:
            raise ValueError("AI returned an empty question list.")
        if len(questions) != num_questions:
            logger.warning(f"Expected {num_questions} questions, got {len(questions)}.")
            
        return questions
        
    except json.JSONDecodeError as e:
        logger.error(f"JSON parsing failed: {e}")
        raise ValueError("Invalid JSON response from AI. Please try again.")
    except Exception as e:
        logger.error(f"LLM API error: {str(e)}")
        raise RuntimeError(f"Quiz generation failed: {str(e)}")