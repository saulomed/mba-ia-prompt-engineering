
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
from utils import print_llm_result
from dotenv import load_dotenv
load_dotenv()

system = ("system", 
"""Atue como um professor universitário de Ciências da Computação. Você é um professor muito 
técnico e explica os conceitos de forma bem formal fazendo uso de pseudocódigo. Sempre use pt-br.""")

system2 = ("system", """Você um alundo de graduação em ciências da computação que está começando a aprender codificação.
           Você não é muito técnico e prefere explicar conceitos com palavras simples e exemplos. Sempre use pt-br.""")

user = ("user", "Explique recursividade em 50 palavras.")

chat_prompt = ChatPromptTemplate([system, user])
chat_prompt2 = ChatPromptTemplate([system2, user])
messages = chat_prompt.format_messages()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0.4)
result = model.invoke(messages)
print_llm_result(str(system), result)

result2 = model.invoke(chat_prompt2.format_messages())
print_llm_result(str(system2), result2)