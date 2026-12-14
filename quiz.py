this_dict = {
    "What is the capital of France? ": "paris",
    "What is the chemical symbol for gold? ": "au",
    "What planet is known as the red planet? ": "mars",
    "How many continents are there? ": "7",
    "What is the largest planet in our solar system? ": "jupiter",
    "What is the capital of Japan? ": "tokyo",
    "What gas do plants absorb from the air? ": "carbon dioxide",
    "How many sides does a hexagon have? ": "6",
}

score = 0

for question, answer in this_dict.items():
    user_answer = input(question).strip().lower()
    if user_answer == answer:
        print("Correct")
        score += 1
    else:
        print(f"Wrong, it was {answer}")

print(f"You got {score} out of {len(this_dict)}")