import random
# numbers = []
# # create list of 20 random numbers (1–50)
# for i in range(20):
#     numbers.append(random.randint(1, 50))

# print("List:", numbers)

import random
x = [0,1,2,3,4,5,6,7,8,9]
random.shuffle(x)

for i in range(5):
    y = x[i]
print("question1", question(y))

