import json
import os
from ollama import chat

MEMORY_FILE = "memory.json"


# -----------------------------
# Load Memory
# -----------------------------
def load_memory():
    default_memory = {
        "user_info": {},
        "chat_history": {}
    }

    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r") as f:
                return json.load(f)
        except:
            return default_memory

    return default_memory


# -----------------------------
# Save Memory
# -----------------------------
def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)


memory = load_memory()

print("🤖 TinyLlama Memory Agent")
print("Type quit to exit\n")

while True:

    user = input("You: ").strip()

    if user.lower() == "quit":
        break

    # -----------------------------
    # Save personal information
    # -----------------------------

    if "my name is" in user.lower():

        name = user.split("is", 1)[1].strip()

        memory["user_info"]["name"] = name
        save_memory(memory)

        print(f"\nAgent: Nice to meet you {name}! I will remember that.\n")
        continue

    if "i study at" in user.lower():

        college = user.split("at", 1)[1].strip()

        memory["user_info"]["college"] = college
        save_memory(memory)

        print(f"\nAgent: Got it. You study at {college}.\n")
        continue

    if "my skills are" in user.lower():

        skills = user.split("are", 1)[1].strip()

        memory["user_info"]["skills"] = skills
        save_memory(memory)

        print("\nAgent: Skills saved.\n")
        continue

    # -----------------------------
    # Recall memory
    # -----------------------------

    if user.lower() == "what is my name":

        if "name" in memory["user_info"]:
            print(f"\nAgent: Your name is {memory['user_info']['name']}\n")
        else:
            print("\nAgent: I don't know your name yet.\n")

        continue

    if user.lower() == "where do i study":

        if "college" in memory["user_info"]:
            print(f"\nAgent: You study at {memory['user_info']['college']}\n")
        else:
            print("\nAgent: I don't know your college yet.\n")

        continue

    if user.lower() == "what do you know about me":

        print("\n📋 USER PROFILE")
        print(json.dumps(memory["user_info"], indent=4))
        print()

        continue

    # -----------------------------
    # Check Previous Questions
    # -----------------------------

    if user in memory["chat_history"]:

        print("\n🧠 Retrieved From Memory:")
        print(memory["chat_history"][user])
        print()

        continue

    # -----------------------------
    # Build Context
    # -----------------------------

    context = f"""
User Information:
{json.dumps(memory['user_info'], indent=2)}

Use this information if relevant.
"""

    try:

        response = chat(
            model="tinyllama",
            messages=[
                {
                    "role": "system",
                    "content": context
                },
                {
                    "role": "user",
                    "content": user
                }
            ]
        )

        answer = response["message"]["content"]

        print("\nAgent:")
        print(answer)
        print()

        # Save Question + Answer
        memory["chat_history"][user] = answer
        save_memory(memory)

    except Exception as e:
        print("Error:", e)

print("\n✅ Session Ended")