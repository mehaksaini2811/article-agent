# Article Agent

A local article generation agent that runs on a MacBook using Ollama and a local Llama model.

The app asks the user for an article topic, loads writing instructions from `prompts/system_prompt.md`, sends the topic to the local model through Ollama, and prints a structured Markdown article in the terminal.

## Features

- Runs locally with Ollama, without requiring a hosted LLM API.
- Uses a configurable system prompt stored in `prompts/system_prompt.md`.
- Accepts any article topic from the command line.
- Generates a structured article with a title, executive summary, full article, key takeaways, and sources section.
- Keeps the project lightweight with a minimal Python entry point.

## Folder Structure

```text
article-agent/
├── main.py
├── prompts/
│   └── system_prompt.md
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3
- Ollama installed on your Mac
- A local Llama model available in Ollama

This project currently uses `llama3.2` by default:

```python
MODEL = "llama3.2"
```

Make sure the model is available locally:

```bash
ollama pull llama3.2
```

## Setup

Clone the repository:

```bash
git clone <your-repository-url>
cd article-agent
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start Ollama if it is not already running:

```bash
ollama serve
```

In another terminal, confirm the model is installed:

```bash
ollama list
```

## How to Run

Run the app:

```bash
python3 main.py
```

When prompted, enter an article topic:

```text
Enter article topic: AI agents for beginners
```

The app will send the topic and system prompt to the local Llama model, then print the generated article:

```text
--- Generated Article ---

# Recommended Title

## Executive Summary

...

## Article

...

## Key Takeaways

...

## Sources

...
```

## Example Output Description

For the input `AI agents for beginners`, the app should generate a beginner-friendly article about what AI agents are, how they work, why they matter, practical examples, key takeaways, and a sources section.

The exact output will vary depending on the local model, model version, prompt changes, and runtime settings.

## Notes and Limitations

- This app runs against a local Ollama model.
- Web search is not built into the current project.
- The system prompt includes instructions for research, but the model can only use web search if a separate search or retrieval integration is added.
- Without web search, the model relies on its existing training knowledge and may not know the latest facts, statistics, tools, prices, or news.
- Local model output quality depends on the installed model, available memory, and your MacBook's performance.
- Always review generated articles before publishing, especially for factual accuracy, citations, and claims.

## Future Enhancements

- Add optional web search or retrieval-augmented generation.
- Save generated articles to Markdown files.
- Add command-line arguments for topic, model, and output path.
- Support multiple writing styles or prompt templates.
- Add article fact-checking and citation validation.
- Build a simple web UI.
- Add tests for prompt loading and article generation flow.

## License

License placeholder. Add your preferred license here, such as MIT, Apache-2.0, or a private/internal-use notice.
