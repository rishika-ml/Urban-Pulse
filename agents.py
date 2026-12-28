
import os
import requests

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

try:
    import streamlit as st

    for key in ("GROQ_API_KEY", "TAVILY_API_KEY", "OPENWEATHER_API_KEY"):
        value = st.secrets.get(key)
        if value:
            os.environ[key] = str(value)
except Exception:
    pass

from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langchain.agents import create_agent
from tavily import TavilyClient
from rich import print


# ==========================================
# 1. WEATHER TOOL
# ==========================================

@tool
def get_weather(location: str) -> str:
    """
    Get the current weather for a given location.
    """

    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        return "Error: OpenWeather API key is missing."

    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={location}&appid={api_key}&units=metric"
    )

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        data = response.json()

        print("DEBUG:", data)

        if str(data.get("cod")) != "200":
            return f"Error: Unable to fetch weather for {location}."

        weather_description = data["weather"][0]["description"]
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]

        return (
            f"The current weather in {location} is "
            f"{weather_description} with a temperature of "
            f"{temperature}°C and humidity of {humidity}%."
        )

    except requests.RequestException as e:
        return f"Weather API error: {e}"

    except (KeyError, IndexError, TypeError) as e:
        return f"Unable to process weather data: {e}"


# ==========================================
# 2. TAVILY NEWS TOOL
# ==========================================

tavily_api_key = os.getenv("TAVILY_API_KEY")
tavily_client = TavilyClient(api_key=tavily_api_key) if tavily_api_key else None


@tool
def get_news(city: str) -> str:
    """
    Get the latest news for a given city.
    """

    if not tavily_client:
        return "Error: TAVILY_API_KEY is missing."

    try:
        response = tavily_client.search(
            query=f"latest news in {city}",
            search_depth="basic",
            max_results=3
        )

        results = response.get("results", [])

        if not results:
            return f"No news found for {city}."

        news_list = []

        for r in results:

            title = r.get("title", "No title")
            url = r.get("url", "")
            snippet = r.get("content", "")

            news_list.append(
                f"Title: {title}\n"
                f"URL: {url}\n"
                f"Snippet: {snippet}"
            )

        return (
            f"The latest news in {city}:\n\n"
            + "\n\n".join(news_list)
        )

    except Exception as e:
        return f"News API error: {e}"


# ==========================================
# 3. INITIALIZE GROQ LLM
# ==========================================

# ==========================================
# 4. CREATE LANGCHAIN AGENT
# ==========================================

_agent = None


def get_agent():
    global _agent

    if not os.getenv("GROQ_API_KEY"):
        raise ValueError("GROQ_API_KEY is missing.")

    if not os.getenv("TAVILY_API_KEY"):
        raise ValueError("TAVILY_API_KEY is missing.")

    if _agent is None:
        llm = init_chat_model("groq:openai/gpt-oss-120b")
        _agent = create_agent(
            model=llm,
            tools=[get_weather, get_news],
            system_prompt=(
                "You are a helpful City Intelligence Assistant. "
                "You can provide current weather information and "
                "the latest city news. "
                "Use get_weather when the user asks about weather. "
                "Use get_news when the user asks about news. "
                "Always provide clear, concise and accurate answers. "
                "Do not invent weather conditions or news."
            )
        )

    return _agent


# ==========================================
# 5. TERMINAL EXECUTION
# ==========================================

if __name__ == "__main__":

    print("\n[bold green]City Intelligence Agent[/bold green]")
    print("[yellow]Type 'exit' to quit.[/yellow]\n")

    messages = []

    while True:

        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        messages.append({
            "role": "user",
            "content": user_input
        })

        try:

            result = get_agent().invoke({
                "messages": messages
            })

            # Update conversation history
            messages = result["messages"]

            # Display final response
            print("\n[bold green]Assistant:[/bold green]")
            print(result["messages"][-1].content)
            print()

        except Exception as e:

            print(f"[bold red]Error: {e}[/bold red]")
