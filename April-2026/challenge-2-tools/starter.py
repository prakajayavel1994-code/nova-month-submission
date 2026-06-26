from datetime import datetime

def weather(city):
    return f"The weather in {city} is sunny, 32°C."

def age_calculator(birth_date):
    birth = datetime.strptime(birth_date, "%Y-%m-%d")
    today = datetime.today()

    age = today.year - birth.year

    if (today.month, today.day) < (birth.month, birth.day):
        age -= 1

    return f"Age: {age} years"

print(weather("Chennai"))
print(age_calculator("2000-05-15"))