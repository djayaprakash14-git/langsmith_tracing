
from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

prompts = [
    "What is the capital of India? Answer in one word.",
    "Explain what LangSmith is in 3 simple sentences.",
    "Write a detailed 500-word beginner's guide to cricket, covering batting, bowling, fielding and the main formats.",
]

for p in prompts:
    print("PROMPT:", p)
    print("ANSWER:", llm.invoke(p).content)
    print("-" * 50)