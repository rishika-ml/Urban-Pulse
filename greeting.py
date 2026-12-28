from langchain.tools import tool

@tool
def greeting(name: str) -> str:
    """Generate a greeting message for the user"""
    return f"Hello, {name}! Welcome to the AI world."

result = greeting.invoke({"name": "Rishika"})
print(result)