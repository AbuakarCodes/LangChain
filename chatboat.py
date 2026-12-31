from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

while True:
    userInput = input("You :")
    if userInput == "exit":
        print("Its end .....")
        break
    result = model.invoke(userInput)
    print(result.content[0]["text"])