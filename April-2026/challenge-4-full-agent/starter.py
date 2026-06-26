import os
os.environ["BYPASS_TOOL_CONSENT"] = "true"

from datetime import datetime

from strands import Agent
from strands.models.ollama import OllamaModel

# TinyLlama model
model = OllamaModel(
    host="http://localhost:11434",
    model_id="tinyllama:latest"
)

# Weather Tool
def weather(city):
    return f"Weather in {city}: Sunny, 32°C"

# Age Tool
def age_calculator(birth_date):
    birth = datetime.strptime(birth_date, "%Y-%m-%d")
    today = datetime.today()

    age = today.year - birth.year

    if (today.month, today.day) < (birth.month, birth.day):
        age -= 1

    return f"Age: {age} years"

memory = {}

agent = Agent(model=model)

print("🤖 Full Agent Ready!")
print("Type quit to exit")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "quit":
        break

    if "my name is" in user_input.lower():

        memory["name"] = user_input.split("is")[-1].strip()

        print("✅ Name remembered")
        continue

    if "what's my name" in user_input.lower():

        print(memory.get("name", "I don't know your name yet"))
        continue

    if "weather" in user_input.lower():

        print(weather("Chennai"))
        continue

    print(agent(user_input))

print("\n✅ Challenge 4 Complete")