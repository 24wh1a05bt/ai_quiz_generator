def calculate_score(questions: list[dict], user_answers: list[str]) -> dict:
    """Calculate quiz score and generate detailed feedback."""
    correct_count = 0
    incorrect_count = 0
    feedback = []

    for q, user_ans in zip(questions, user_answers):
        is_correct = (user_ans.strip().lower() == q["correct_answer"].strip().lower())
        if is_correct:
            correct_count += 1
        else:
            incorrect_count += 1
            
        feedback.append({
            "question": q["question"],
            "user_answer": user_ans,
            "correct_answer": q["correct_answer"],
            "explanation": q["explanation"],
            "is_correct": is_correct
        })

    total = len(questions)
    percentage = round((correct_count / total) * 100, 2) if total > 0 else 0.0

    return {
        "correct_count": correct_count,
        "incorrect_count": incorrect_count,
        "total": total,
        "percentage": percentage,
        "feedback": feedback
    }