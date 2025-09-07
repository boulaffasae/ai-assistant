# AI Assistant

This project is a Python-based AI assistant web app built with Streamlit, leveraging LangChain and Ollama to process natural language prompts and call custom tools for Drupal module management.

## Features

- Web-based chat interface using Streamlit
- Uses a local or remote large language model (LLM) via Ollama
- Integrates with LangChain for prompt processing and tool binding
- Example tool: `pm_install` to enable Drupal modules via natural language

## Requirements

- Python 3.8+
- See `requirements.txt` for dependencies
- [Streamlit](https://streamlit.io/) for the web UI

## Setup

1. Clone the repository:

   ```bash
   git clone <your-repo-url>
   cd ai-assistant
   ```

2. (Optional) Create and activate a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the Streamlit app:

```bash
streamlit run app.py
```

This will launch a web-based chat interface. You can interact with the AI assistant to enable Drupal modules by typing requests like:

```
Please enable the 'ban' and 'token' modules.
```

The assistant will use the `pm_install` tool to process your request and respond in the chat.

## Customization

- Add more tools by defining Python functions and decorating them with `@tool` from LangChain.
- Change the LLM model or parameters in `app.py` as needed.

## License

MIT
