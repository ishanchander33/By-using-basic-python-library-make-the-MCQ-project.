# Questions
questions = [
    "1. What is the output of print(2 ** 3)?",
    "2. Which data type is immutable?",
    "3. What is used to define a function in Python?",
    "4. What will len('Hello') return?",
    "5. Which keyword is used for loop?",
    "6. What is the output of print(10 // 3)?",
    "7. Which symbol is used for comments in Python?",
    "8. What is the correct file extension for Python files?",
    "9. Which function is used to take input from user?",
    "10. What is the output of print(type(5))?"
]

# Options
ans1 = ["6", "List", "def", "4", "loop", "3", "//", ".pt", "scan()", "<class 'int'>"]
ans2 = ["8", "Tuple", "function", "5", "for", "3.33", "#", ".py", "input()", "<class 'str'>"]
ans3 = ["9", "Dictionary", "fun", "6", "while", "4", "/* */", ".python", "get()", "<class 'float'>"]
ans4 = ["5", "Set", "define", "3", "repeat", "3.0", "<!-- -->", ".pyt", "read()", "<class 'bool'>"]

# Correct answers
correct_answers = [2, 2, 1, 2, 2, 1, 2, 2, 2, 1]

score = 0

print("===== Python MCQ Quiz =====")

# Loop through all questions
for i in range(len(questions)):
    print("\n" + questions[i])
    print("1.", ans1[i])
    print("2.", ans2[i])
    print("3.", ans3[i])
    print("4.", ans4[i])
    
    # Take user input
    user_answer = int(input("Enter your answer (1-4): "))
    
    # Check answer
    if user_answer == correct_answers[i]:
        print("Correct ✅")
        score += 1
    else:
        print("Wrong ❌")
        print("Correct answer is:", correct_answers[i])

# Final score
print("\n===== Quiz Finished =====")
print("Your Score:", score, "/ 10")