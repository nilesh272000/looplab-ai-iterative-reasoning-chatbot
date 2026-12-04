"""LLM reviewer; its score is an estimate, not a fact check."""
import json

def evaluate_answer(client, model, question, answer):
    prompt = f"""Review the answer for relevance, clarity, completeness, and unsupported claims.
Return ONLY JSON: {{"score": 1-10, "passed": true/false, "feedback": "short actionable feedback"}}.
Question: {question}
Answer: {answer}"""
    response = client.chat.completions.create(
        model=model, temperature=0, response_format={"type": "json_object"},
        messages=[{"role": "user", "content": prompt}],
    )
    data = json.loads(response.choices[0].message.content or "{}")
    return {
        "score": max(1, min(10, int(data.get("score", 1)))),
        "passed": bool(data.get("passed", False)),
        "feedback": str(data.get("feedback", "Improve clarity and completeness.")),
    }
