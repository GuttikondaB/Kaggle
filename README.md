# Agents Capstone Starter — Enterprise Agent Track

This repository is a Kaggle Capstone starter project for the **Enterprise Agent** track.
It demonstrates:
- A PlannerAgent (LLM-powered)
- Parallel WorkerAgents using tools (search stub, code execution)
- Session & long-term memory (SQLite)
- Observability (logging)
- Simple evaluation agent and metrics

## How to run (CLI)

1. Create and activate a virtualenv
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```
2. Copy `.env.sample` to `.env` and add credentials if desired.
3. Run (example):
   ```bash
   python main.py --problem "Analyze support ticket themes for product X"
   ```
4. Or run the API server:
   ```bash
   python main.py --serve
   # POST to http://127.0.0.1:5000/api/run with JSON {"problem":"..."}
   ```

## Notes
- This repo uses a mocked LLM response when no key is provided to keep it safe for sharing.
- DO NOT commit real API keys.
