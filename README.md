# Personal AI Study Task Coach

[![CI](https://github.com/riazaslam029/Personal-AI-Study-Task-Coach/actions/workflows/ci.yml/badge.svg)](https://github.com/riazaslam029/Personal-AI-Study-Task-Coach/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A local Streamlit app that helps you study from your own notes and organize assignments. Ask questions grounded in uploaded documents, or use the assistant to turn coursework into a plan.

## Features

- Upload PDF, TXT, Markdown, and CSV notes.
- Ask questions answered from the uploaded notes.
- Organize study tasks by due date and priority.
- Use OpenAI or Anthropic models through their APIs.
- Keep the app, notes, and task list on your machine.

## Requirements

- Python 3.10 or newer.
- An API key for OpenAI or Anthropic.

## Quick start

1. Clone the repository and enter its directory:

   ```bash
   git clone https://github.com/riazaslam029/Personal-AI-Study-Task-Coach.git
   cd Personal-AI-Study-Task-Coach
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

   On Windows PowerShell, activate it with `.venv\Scripts\Activate.ps1`.

3. Install dependencies and configure a provider:

   ```bash
   pip install -r requirements.txt
   cp .env.example .env
   ```

   Add your `OPENAI_API_KEY` or `ANTHROPIC_API_KEY` to `.env`. Keep API keys private and never commit `.env`.

4. Start the app:

   ```bash
   streamlit run app.py
   ```

5. Upload notes from the sidebar and ask a question or add a task.

## Data and privacy

Uploaded notes are stored in `data/notes/` and tasks in `data/tasks/tasks.json`. These files are local to the app directory. When you ask a question, the app sends the question and note context to the configured model provider to generate a response; review that provider's privacy and data-retention policies before using sensitive material. Do not upload confidential or personally identifying information unless you have permission to share it with that provider.

The app's answers are intended to be grounded in the uploaded context, but AI output can be incomplete or incorrect. Verify important information against your original materials.

## Configuration

The app reads API keys from environment variables or a local `.env` file. If both provider keys are set, OpenAI is selected by default. The default models are `gpt-4o-mini` and `claude-3-5-haiku-20241022`; model defaults can be changed in `utils.py`.

## Development

Install the requirements, then run a syntax check:

```bash
python -m compileall -q app.py utils.py
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines and [SECURITY.md](SECURITY.md) for vulnerability reporting.

## License

This project is distributed under the MIT License. See [LICENSE](LICENSE) for details.
