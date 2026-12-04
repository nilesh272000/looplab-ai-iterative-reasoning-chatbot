import pytest
from loop_engine import run_improvement_loop

def test_refines_until_pass():
    def generate(q, previous_answer=None, feedback=None):
        return "Draft" if previous_answer is None else "Improved"
    def evaluate(q, answer):
        return {"score": 4, "passed": False, "feedback": "Add detail."} if answer == "Draft" else {"score": 9, "passed": True, "feedback": "Good."}
    result = run_improvement_loop("Explain loops", generate, evaluate, 2)
    assert result["initial_answer"] == "Draft"
    assert result["final_answer"] == "Improved"
    assert len(result["reviews"]) == 2

def test_stops_if_first_answer_passes():
    calls = []
    def generate(q, previous_answer=None, feedback=None):
        calls.append(q)
        return "Good"
    def evaluate(q, answer):
        return {"score": 9, "passed": True, "feedback": "Good."}
    result = run_improvement_loop("Question", generate, evaluate, 3)
    assert len(calls) == 1
    assert len(result["reviews"]) == 1

def test_respects_round_limit():
    calls = []
    def generate(q, previous_answer=None, feedback=None):
        calls.append(1)
        return str(len(calls))
    def evaluate(q, answer):
        return {"score": 2, "passed": False, "feedback": "Try again."}
    result = run_improvement_loop("Question", generate, evaluate, 2)
    assert len(calls) == 3
    assert len(result["reviews"]) == 3

def test_empty_question_rejected():
    with pytest.raises(ValueError):
        run_improvement_loop(" ", lambda q: "x", lambda q, a: {}, 1)
