# LoopLab AI — Iterative Reasoning Chatbot

A simple Python chatbot demo using a **generate → review → improve** workflow. It drafts an answer, asks a reviewer model to assess it, and optionally refines it using feedback.

**Scope note:** This is an application-level prompting workflow inspired by iterative refinement. It does not reproduce SenseNova-Loop 9B, its shared-weight transformer architecture, or manifold-constrained hyper-connections (mHC).

## Features
- Streamlit chat interface
- Separate answer-generation and review steps
- Configurable one-to-three improvement rounds
- View first draft and reviewer feedback
- Testable loop engine; unit tests use mocks and make no API calls

## Architecture
```text
Question → Answer generator → Draft → Reviewer
                                      ├─ score >= 8 → Display
                                      └─ score < 8 → Refine → Reviewer (within limit)
```

## Stack
Python, Streamlit, OpenAI Python SDK, python-dotenv, Pytest.

## Windows setup
```cmd
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
copy .env.example .env
```
Edit `.env` and add your API key:
```env
OPENAI_API_KEY=your_actual_key
OPENAI_MODEL=gpt-4o-mini
```
Run:
```cmd
streamlit run app.py
```
Open the local URL shown by Streamlit (normally `http://localhost:8501`).

## Tests
```cmd
pytest -q
```
Tests use mock callbacks and need no API key.

## GitHub upload
Create an empty GitHub repository named `looplab-ai-iterative-reasoning-chatbot`. From this project directory:
```cmd
git init
git branch -M main
git config user.name "Nilesh Kendre"
git config user.email "nileshkendre272000@gmail.com"
git add .
git commit -m "Initial release: LoopLab AI iterative reasoning chatbot"
git remote add origin https://github.com/nilesh272000/looplab-ai-iterative-reasoning-chatbot.git
git push -u origin main
```
If `origin` already exists, use `git remote set-url origin https://github.com/nilesh272000/looplab-ai-iterative-reasoning-chatbot.git`.

## Limitations
Reviewer scores are subjective LLM estimates, not verified correctness measurements. A high score does not guarantee truth or completeness. API usage may incur charges. Avoid submitting confidential or regulated information unless authorized. Live chat requires an OpenAI API key.

## Structure
```text
LoopLab-AI/
├── app.py
├── evaluator.py
├── loop_engine.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── tests/test_loop.py
```

## License
MIT
