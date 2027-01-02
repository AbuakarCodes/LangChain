from langchain_google_genai import ChatGoogleGenerativeAI
from typing_extensions import TypedDict
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

class Person(TypedDict):
    name: str
    age: int
    occupation: str
    
    
structured_model = model.with_structured_output(Person)

response = structured_model.invoke(
    "ima so bat it"
)

print(response)