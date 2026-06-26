import json
import os

from strands import Agent
from strands.models.ollama import OllamaModel

MEMORY_FILE = "memory.json"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return {}

def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)

memory = load_memory()

model = OllamaModel(
    host="http://localhost:11434",
    model_id="tinyllama:latest"
)

agent = Agent(model=model)

print("🧠 Memory Agent Ready!")
print("Type quit to exit.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "quit":
        break

    if "my name is" in user_input.lower():
        memory["name"] = user_input.split("is")[-1].strip()
        save_memory(memory)
        print("✅ Name remembered!")
        continue

    if "i love" in user_input.lower():
        memory["food"] = user_input.split("love")[-1].strip()
        save_memory(memory)
        print("✅ Preference remembered!")
        continue

    if "what do you know about me" in user_input.lower():
        print(memory)
        continue

    prompt = f"""
Memory: {memory}

User: {user_input}
"""

    print(agent(prompt))

print("✅ Challenge 3 Complete!")