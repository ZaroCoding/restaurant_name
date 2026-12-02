from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.7)

prompt_template_name = PromptTemplate.from_template(
    "I want to open a restaurant for {cuisine} food. Suggest a fancy name for this. Reply with only the name."
)
name_chain = prompt_template_name | llm | StrOutputParser()

prompt_template_items = PromptTemplate.from_template(
    "Suggest some menu items for {restaurant_name}. Return them as a comma separated list only, with no other text."
)
items_chain = prompt_template_items | llm | StrOutputParser()

full_chain = (
    RunnablePassthrough.assign(restaurant_name=name_chain)
    | RunnablePassthrough.assign(menu_items=items_chain)
)


def generate_restaurant_name_and_items(cuisine):
    return full_chain.invoke({"cuisine": cuisine})


if __name__ == "__main__":
    print(generate_restaurant_name_and_items("Italian"))