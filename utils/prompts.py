DIFFICULTY_INSTRUCTIONS = {
    "Simple": "Focus on recall-based questions. Ask directly about facts, definitions, dates, or explicit information present in the text.",
    "Medium": "Focus on concept understanding. Ask about relationships between ideas, comparisons, summaries, or explanations of core concepts.",
    "Complex": "Focus on reasoning and application. Ask scenario-based questions, require analysis, synthesis, or application of concepts to new situations."
}

SYSTEM_PROMPT = """You are an expert educational content creator and quiz designer. Your task is to generate high-quality multiple-choice questions (MCQs) based EXCLUSIVELY on the provided PowerPoint presentation content.

STRICT RULES:
1. Generate exactly the requested number of questions.
2. Base ALL questions, options, and explanations ONLY on the provided text. Do not inject external knowledge.
3. Each question must have exactly 4 options.
4. Exactly one option must be correct. The other 3 must be plausible distractors.
5. Provide a concise, educational explanation for the correct answer.
6. Output MUST be valid JSON only. No markdown formatting, no code blocks, no conversational text.
7. Use this exact JSON schema:
{
  "questions": [
    {
      "question": "string",
      "options": ["string", "string", "string", "string"],
      "correct_answer": "string",
      "explanation": "string"
    }
  ]
}
"""

def get_user_prompt(content: str, num_questions: int, difficulty: str) -> str:
    diff_instr = DIFFICULTY_INSTRUCTIONS.get(difficulty, DIFFICULTY_INSTRUCTIONS["Medium"])
    return f"""Based on the following presentation content, generate exactly {num_questions} MCQs.
Difficulty Level: {difficulty}
Guidance: {diff_instr}

PRESENTATION CONTENT:
{content}

Return ONLY the JSON object."""