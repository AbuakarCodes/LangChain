from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from typing_extensions import TypedDict
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

 
class Person(TypedDict):
    PaperName: str
    PaperLength: int
    famousCmponies: str
    
    
 

structured_model = model.with_structured_output(Person)
 
     
taplet1 = PromptTemplate(
    template='genrate a detailed note on {topic}',
    input_variables=["topic"]
    )

taplet2 = PromptTemplate(
    template='summarize it {text}',
    input_variables=["text"]
    )

chain = taplet1 | model | taplet2 | structured_model


result = chain.invoke({"topic":"Gen AI"})
print(result) 
   
    
# structured_model = model.with_structured_output(Person)

# response = structured_model.invoke(
#     "ima so bat it"
# )

# print(response)