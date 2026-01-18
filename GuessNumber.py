from random import randint


isValidation = False
n, m = 0, 0

while (not isValidation):
    n = int(input("please input minimum number(int):"))
    m = int(input("please input maximum number(int):"))
    if not n < m:
        print("input minimum num < maximum num")
    else:
        isValidation = True

RandomNumber = randint(n, m)
isCorrect = False

while (not isCorrect):
    inputNum = int(input("Guess Number!:"))
    if RandomNumber != inputNum:
        print("incorrect")
    else:
        isCorrect = True

print("Success!")
