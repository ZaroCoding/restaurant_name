# Version #1
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq

# load_dotenv()

# llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.7)

# response = llm.invoke("I want to open a restaurant for Indian food. Suggest a fancy name for this.")

# print(response)
# print("-----")
# print(response.content)

# # Version #2
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# from langchain_core.prompts import PromptTemplate

# load_dotenv() # loads the apis into the program's environment variables.
# # basically pins them on a notice board which the program can read.

# # this ChatGroq takes the groq's api key from the notice board and uses it.
# llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.7)

# prompt_without_cuisine_name = PromptTemplate.from_template(
#     "I want to open a restaurant for {cuisine} food. Suggest a fancy name for this. Reply with only the name."
# )

# filled_prompt = prompt_without_cuisine_name.invoke({"cuisine": "indian"})
# print(filled_prompt.to_string())

# response = llm.invoke(filled_prompt)
# print(response.content)

# Version #3 
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.7)

# prompt for restaurant name
prompt_template_name = PromptTemplate.from_template(
    "I want to open a restaurant for {cuisine} food. Suggest a fancy name for this. Reply with only the name."
)

name_chain = prompt_template_name | llm | StrOutputParser()

#Prompt for items in that restaurant 
prompt_template_items = PromptTemplate.from_template(
    "Suggest some menu items for {restaurant_name}. Return them as a comma separated list only, with no other text."
)

items_chain = prompt_template_items | llm | StrOutputParser()

# simple_chain = {"restaurant_name": name_chain} | items_chain

# print(simple_chain.invoke({"cuisine": "Indian"}))

full_chain = (
    RunnablePassthrough.assign(restaurant_name=name_chain)
    | RunnablePassthrough.assign(menu_items=items_chain)
)

result = full_chain.invoke({"cuisine": "Indian"})

print(result)
print("Name:", result["restaurant_name"])
print("Menu:", result["menu_items"])