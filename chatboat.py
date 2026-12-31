from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

chatHistory = [
    SystemMessage(content="you being made by abubakar")
]

while True:
    userInput = input("You : ")
    
    if userInput == "exit":
        print("Its end .....")
        break
    chatHistory.append(HumanMessage(content=userInput))
    result = model.invoke(chatHistory)
    chatHistory.append(AIMessage(content= result.content[0]["text"]))
    print("AI : ", result.content[0]["text"])
    
print(chatHistory) 