from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

chatHistory = []

while True:
    userInput = input("You : ")
    
    if userInput == "exit":
        print("Its end .....")
        break
    chatHistory.append(userInput)
    result = model.invoke(chatHistory)
    chatHistory.append(result.content[0]["text"])
    print("AI : ", result.content[0]["text"])
    
print(chatHistory) 