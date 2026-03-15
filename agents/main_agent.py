import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from langchain.agents import initialize_agent, AgentType
from langchain.llms import HuggingFacePipeline
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from transformers import pipeline

from tools.hospitals_tool import hospitals_db_tool
from tools.institutions_tool import institutions_db_tool
from tools.restaurants_tool import restaurants_db_tool
from langchain_community.tools.tavily_search import TavilySearchResults

os.environ["TAVILY_API_KEY"] = "Ytvly-dev-4VQfvK-0A8vxs3NV5Lx1tQUP7u0znqO21QqK4cqnvdKAlYRQD"

search_tool = TavilySearchResults(max_results=3)

tools = [
    hospitals_db_tool,
    institutions_db_tool,
    restaurants_db_tool,
    search_tool
]

model_name = "google/flan-t5-base"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

from transformers import pipeline

pipe = pipeline(task="text2text-generation", model="t5-small")
result = pipe("Translate English to French: Hello world")
print(result)

llm = HuggingFacePipeline(pipeline=pipe)

agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

while True:
    query = input("Ask something: ")
    response = agent.run(query)
    print(response)



