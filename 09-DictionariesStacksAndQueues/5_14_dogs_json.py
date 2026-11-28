import json

with open('dogs.json', 'r', encoding='utf-8') as file:
    dogs = json.load(file)

print("Dogs younger than 5 years:")
for dog in dogs:
    if dog.get('age', 0) < 5:
        for key, value in dog.items():
            print(f"{key}: {value}")
        print()
