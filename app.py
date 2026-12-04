import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
from evaluator import evaluate_answer
from loop_engine import run_improvement_loop

load_dotenv()
st.set_page_config(page_title="LoopLab AI", page_icon="🔁")
st.title("🔁 LoopLab AI")
st.caption("Generate → review → improve")

with st.sidebar:
    rounds = st.slider("Maximum improvement rounds", 1, 3, 2)
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    st.caption(f"Model: {model}")
    st.info("The review score is an LLM estimate, not a factual correctness guarantee.")

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    st.warning("Add your OpenAI API key to a .env file.")
    st.code("OPENAI_API_KEY=your_key_here\nOPENAI_MODEL=gpt-4o-mini")
    st.stop()

client = OpenAI(api_key=api_key)

def generate(question, previous_answer=None, feedback=None):
    if previous_answer:
        prompt = f"Question: {question}\nPrevious answer: {previous_answer}\nFeedback: {feedback}\nRewrite the answer addressing the feedback. Be accurate and state uncertainty."
    else:
        prompt = f"Answer clearly and accurately. State uncertainty when needed.\nQuestion: {question}"
    response = client.chat.completions.create(
        model=model, temperature=0.2,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content or ""

def review(question, answer):
    return evaluate_answer(client, model, question, answer)

if "history" not in st.session_state:
    st.session_state.history = []

for item in st.session_state.history:
    with st.chat_message("user"):
        st.write(item["question"])
    with st.chat_message("assistant"):
        st.markdown(item["final_answer"])
        with st.expander("Improvement process"):
            st.write("First draft:", item["initial_answer"])
            for i, result in enumerate(item["reviews"], 1):
                st.write(f"Review {i}: {result['score']}/10 — {result['feedback']}")

question = st.chat_input("Ask a question...")
if question:
    with st.chat_message("user"):
        st.write(question)
    with st.chat_message("assistant"):
        with st.spinner("Working through the review loop..."):
            try:
                result = run_improvement_loop(question, generate, review, rounds, 8)
                st.markdown(result["final_answer"])
                with st.expander("Improvement process"):
                    st.write("First draft:", result["initial_answer"])
                    for i, item in enumerate(result["reviews"], 1):
                        st.write(f"Review {i}: {item['score']}/10 — {item['feedback']}")
                st.session_state.history.append({"question": question, **result})
            except Exception as exc:
                st.error(f"Request failed: {exc}")
