# ⚡ NeuraBash

**The AI terminal for developers.**

NeuraBash is a lightweight, developer-first AI assistant that lives in your terminal — not your browser. It's built for speed, focus, and zero distractions. Why waste memory on a Chrome tab when you can run AI directly in your command line?

> AI meets Bash — minimal RAM, maximum productivity.

---

## 🚀 Features

| Feature | Description |
|---|---|
| **Dual AI Modes** | Run online with OpenAI GPT-4, or fully offline with Ollama / local LLMs |
| **Code-Focused Chat** | Talks like a senior dev, not a generic chatbot |
| **Repo Analyzer** | Scans a codebase and generates summaries and insights |
| **Code Explainer** | Explains files or functions in plain, concise English |
| **Auto Test Generator** | Creates unit tests automatically using `pytest` |
| **Architecture Visualizer** | Builds ASCII or graph-based architecture maps |
| **Lightweight** | Runs entirely in your terminal — no browser, no lag |

---

## 📦 Installation

```bash
git clone https://github.com/<your-username>/neurabash.git
cd neurabash
pip install -e .
```

---

## 🛠️ Usage

```bash
neurabash chat                # Start an interactive AI chat session
neurabash analyze <path>      # Analyze a repo or file
neurabash explain <file>      # Explain a specific file or function
neurabash test <file>         # Generate pytest unit tests
neurabash map                 # Visualize project architecture
```

> Replace the above with your actual CLI commands once finalized.

---

## ⚙️ Configuration

NeuraBash supports two modes:

- **Online mode** — uses OpenAI's GPT-4 API. Requires an `OPENAI_API_KEY` environment variable.
- **Offline mode** — uses a local LLM via [Ollama](https://ollama.ai). No API key or internet connection required.

```bash
export OPENAI_API_KEY="your-key-here"   # for online mode
```

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome. Feel free to open a pull request or issue on GitHub.

---

## 📄 License

MIT
