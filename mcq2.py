# List 1: Questions (10 questions)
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

# List 2: Answer option 1
ans1 = [
    "6", "List", "def", "4", "loop", "3", "//", ".pt", "scan()", "<class 'int'>"
]

# List 3: Answer option 2
ans2 = [
    "8", "Tuple", "function", "5", "for", "3.33", "#", ".py", "input()", "<class 'str'>"
]

# List 4: Answer option 3
ans3 = [
    "9", "Dictionary", "fun", "6", "while", "4", "/* */", ".python", "get()", "<class 'float'>"
]

# List 5: Answer option 4
ans4 = [
    "5", "Set", "define", "3", "repeat", "3.0", "<!-- -->", ".pyt", "read()", "<class 'bool'>"
]

# List 6: Correct answer number (1 to 4)
correct_answers = [2, 2, 1, 2, 2, 1, 2, 2, 2, 1]

import random
x = [0,1,2,3,4,5,6,7,8,9]
print (x)
random.shuffle(x)
print(x )
right = 0
wrong = 0
tot = 0


# Example: Print all MCQs

for i in range(5):       # or10
    y = x[i]
    print(questions[y])
    print("1.", ans1[y])
    print("2.", ans2[y])
    print("3.", ans3[y])
    print("4.", ans4[y])
    print("enter the choice=1-4")
    ch = int(input("enter the choice:"))
    
    print("-" * 40)
    if ch ==correct_answers[y]:
        right = right+1
    else: 
        wrong = wrong+1

print("="*40)       
print("total right anwser ",right)
print("total wrong answer", wrong)


