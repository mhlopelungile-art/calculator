score = 0 

print("Welcome to the quiz!")

answer1 = input("what does CPU stand for?")
if answer1.lower() == "central processing unit":
    print("Correct!")
    score += 1
else:
    print("wrong!")

answer2 = input("what does ram stand for?")
if answer2.lower() == "random access memory":
    print("Correct!")
    score += 1
else:
    print("wrong!")

answer3 = input("what does url stand for?")
if answer3.lower() == "uniform resource locator":
    print("Correct!")
    score += 1
else:
    print("wrong!")

    