
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables from .env
load_dotenv()

# Initialize ChatOpenAI
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

# Define the prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful nutrition assistant."),
    ("human",
     "Suggest exactly 5 healthy breakfast ideas. "
     "Format the response as a numbered list, "
     "one idea per line. "
     "Do not include any preamble or introduction.")
])

# Create the chain
chain = prompt | llm

# Invoke the model
response = chain.invoke({})

# Print only the response text
print(response.content)
