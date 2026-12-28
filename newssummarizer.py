from dotenv import load_dotenv
load_dotenv()
from langchain_tavily import TavilySearch
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

search_tool = TavilySearch(max_result = 5)
llm = init_chat_model("groq:openai/gpt-oss-120b")
prompt = ChatPromptTemplate.from_template(
    """
    You are a helpful assistant 
    summarizes the following news into clear bullet points
    {news}
    """
)
chain = prompt | llm | StrOutputParser()
news_result = search_tool.invoke("latest AI news of 2026")
result = chain.invoke({"news": news_result})
print(result)