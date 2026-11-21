# NeuraBash

**An AI chat that lives in your terminal and talks like a senior engineer: short answers, no browser tab.**

![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-4a3421)

Why spend memory on a Chrome tab when you can ask from the command line? NeuraBash runs in the
terminal, uses OpenAI online or a local model offline, and has two built-in tools for reading code.

## What it does

- **Two modes**: online with OpenAI (`gpt-4o-mini`), or offline through [Ollama](https://ollama.ai)
  using a local `codellama` model
- **Short, direct answers**, tuned to sound like a senior engineer and not a manual
- **`/analyze <path>`**: summarize a repo or folder
- **`/explain <file>`**: explain a code file in plain English
- **Chat history** you can view and clear (`/history`, `/clear`)

## Run it

Needs Python 3.8 or newer.

```bash
git clone https://github.com/mountstorm/neurabash.git
cd neurabash
pip install -e .
neurabash
```

At the prompt, choose `online` or `offline`, then chat. Type `/help` for commands.

**Online mode** needs an OpenAI key:

```bash
export OPENAI_API_KEY="your-key-here"
```

**Offline mode** needs Ollama installed and a model pulled:

```bash
ollama pull codellama
```

## Known limitations

- **There is one command, not several.** Everything runs inside the chat session through slash
  commands. There is no `neurabash analyze` subcommand yet.
- **Models are hard-coded**: `gpt-4o-mini` online and `codellama` offline.
- **Test generation and architecture maps are not built.** They were planned and are not in the code.
- **Offline mode shells out to `ollama run`**, so Ollama has to be on your `PATH`.

Made by [Muzaffar Khaydarov](https://github.com/mountstorm).
