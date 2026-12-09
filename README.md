# AI SEO Blog Generator

A Streamlit app for generating SEO focused blog drafts with AI providers, then previewing and downloading the result.

## Features

- Generate a blog from a topic, target keyword, audience, tone, and readability preferences.
- Use Gemini, Groq, or a compatible Ollama endpoint for content generation.
- Find relevant stock images with the Pexels API and include them in the article.
- Preview the formatted article and download the generated content.

## Requirements

- Python 3.10 or newer
- API keys for the providers and image service you plan to use
- A reachable Ollama-compatible service if you want to use Ollama

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run main.py
```

The app can use environment variables or Streamlit secrets. Create `.streamlit/secrets.toml` with the keys you need:

```toml
GEMINI_API_KEY = "your-gemini-api-key"
GROQ_API_KEY = "your-groq-api-key"
PEXELS_API_KEY = "your-pexels-api-key"
OLLAMA_MODEL = "qwen2.5:3b"
```

For Ollama, configure `OLLAMA_URL` as needed. See [DEPLOYMENT.md](DEPLOYMENT.md) for deployment guidance.

Never commit API keys or `.streamlit/secrets.toml`.

## Deploy to Streamlit Community Cloud

1. Push this repository to GitHub.
2. Create an app at [Streamlit Community Cloud](https://share.streamlit.io/).
3. Select this repository and use `main.py` as the app file.
4. Add the required API keys in the app's Secrets settings.

## Dependencies

Dependencies are listed in [requirements.txt](requirements.txt).
