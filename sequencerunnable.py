
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. Create the prompt
prompt = ChatPromptTemplate.from_messages([
    ("human", "Explain {topic} in simple words")
])

# 2. Initialize the model
model = init_chat_model("groq:openai/gpt-oss-120b")

# 3. Create the output parser
parser = StrOutputParser()

# 4. Create the chain
chain = prompt | model | parser

# 5. Invoke the chain
result = chain.invoke({"topic": "Machine Learning"})

print(result)
