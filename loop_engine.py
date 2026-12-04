"""Simple and testable generate-review-improve workflow."""

def run_improvement_loop(question, generate_fn, evaluate_fn, max_iterations=2, passing_score=8):
    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")
    if max_iterations < 0:
        raise ValueError("max_iterations cannot be negative.")

    initial = generate_fn(question)
    answer = initial
    reviews = []

    for attempt in range(max_iterations + 1):
        review = evaluate_fn(question, answer)
        reviews.append(review)
        try:
            score = float(review.get("score", 0))
        except (TypeError, ValueError):
            score = 0
        if review.get("passed") or score >= passing_score:
            break
        if attempt == max_iterations:
            break
        answer = generate_fn(
            question,
            previous_answer=answer,
            feedback=review.get("feedback", "Improve clarity and completeness."),
        )

    return {"initial_answer": initial, "final_answer": answer, "reviews": reviews}
