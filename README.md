# Hugging Face Agents Course — Local Ollama Agent

A local Gradio chat app built with [smolagents](https://github.com/huggingface/smolagents), using Ollama's `qwen2:7b` model through LiteLLM. The project is based on the [Hugging Face First Agent template](https://huggingface.co/spaces/agents-course/First_agent_template) and adapted to run against a local model.

## Features

- CodeAgent powered by Ollama via `LiteLLMModel`
- Gradio chat interface
- A timezone lookup tool
- A character comparison tool

## Architecture

![Project architecture](docs/architecture.svg)

Gradio passes each chat message to `CodeAgent`. The agent asks the Ollama model what to do, then executes generated Python locally. That code can call the registered tools; execution results are sent back to the model until it returns a final answer.

## Requirements

- Windows, macOS, or Linux
- Python 3.10 or later (developed with Python 3.12)
- [Ollama](https://ollama.com/) installed and running
- The `qwen2:7b` model downloaded in Ollama

## Tested hardware

- CPU: AMD Ryzen 7 9800X3D
- GPU: NVIDIA GeForce RTX 5070 Ti with 16 GB VRAM
- Memory: 32 GB DDR5-6000 CL28

## Practical minimum hardware

These are estimated minimums for the configured `qwen2:7b` model, not official Ollama requirements. Ollama lists this model download at about 4.4 GB; the running model also needs memory for the context and runtime.

- Memory: 16 GB system RAM
- CPU: a modern 64-bit processor; CPU inference works but will be slower
- GPU: optional. For GPU inference, aim for at least 8 GB VRAM; more VRAM gives additional room for the model and context
- Storage: at least 10 GB free for Ollama, the model, Python environment, and project files

The app is expected to run more comfortably with 32 GB RAM and a GPU with 12 GB or more VRAM. Actual performance varies with context length, other running applications, and how much of the model Ollama can place on the GPU. [Ollama's Qwen2 listing](https://ollama.com/library/qwen2) shows the `qwen2:7b` download size.

## Setup on Windows

Open PowerShell in this project folder and create a virtual environment:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install smolagents==1.26.0 "gradio==5.50.0" "litellm==1.109.2" pytz pyyaml python-dotenv
```

Start Ollama and download the configured model if needed:

```powershell
ollama pull qwen2:7b
ollama list
```

Run the app:

```powershell
python agent.py
```

Open the local Gradio URL printed in the terminal (typically `http://127.0.0.1:7860`). Keep the terminal and Ollama running while you use the app.

## Configuration

The model and Ollama endpoint are configured in `agent.py`:

```python
model_id="ollama_chat/qwen2:7b"
api_base="http://127.0.0.1:11434"
```

If you change the Ollama model, update `model_id` to match a model shown by `ollama list`.

The app loads `prompts.yaml` as a custom prompt template. Its required keys depend on the installed `smolagents` version. With the documented `smolagents==1.26.0`, the template must include all required prompt keys; alternatively, remove `prompt_templates=prompts` from the `CodeAgent` call to use the package's built-in templates.

## Project files

- `agent.py` — model setup, tool registration, and Gradio launch
- `tools.py` — functions exposed to the agent
- `Gradio_UI.py` — chat interface and streaming display
- `prompts.yaml` — agent prompt templates
- `demo.py` — separate demo script

## Security

Never commit `.env`, API tokens, or other credentials. This repository's `.gitignore` excludes environment files and virtual environments. If a token has been exposed, revoke it with its provider and create a replacement.

## Notes

This is a learning project, not a hardened service. A `CodeAgent` can execute generated Python code, so only run it in an environment and with prompts you trust. `Gradio_UI.py` launches with `share=True`; remove that option if you do not want a public share link.

## Credits

Based on the [Hugging Face Agents Course First Agent template](https://huggingface.co/spaces/agents-course/First_agent_template).
