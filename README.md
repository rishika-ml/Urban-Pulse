## City Intelligence AI

This is a Streamlit chat app that uses Groq, Tavily, and OpenWeather.

### Run locally

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Create a local `.env` file:

```env
GROQ_API_KEY=your_groq_key
TAVILY_API_KEY=your_tavily_key
OPENWEATHER_API_KEY=your_openweather_key
```

### Deploy to Streamlit Community Cloud

1. Push this repository to GitHub.
2. Open Streamlit Community Cloud and create a new app.
3. Select this repository and set the main file path to `app.py`.
4. In **App settings > Secrets**, add:

```toml
GROQ_API_KEY = "your_groq_key"
TAVILY_API_KEY = "your_tavily_key"
OPENWEATHER_API_KEY = "your_openweather_key"
```

5. Deploy the app. The secrets are loaded into the app before the agent is initialized.
