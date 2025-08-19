g = input("What is your gender (m/f/o)?  ")
a = int(input("What is your age (int only)? "))

if g == "m" and a < 18:
    print("You are a boy")
elif g == "f" and a < 18:
    print("You are a girl")
elif g == "m" and a >= 18:
    print("You are a man")
elif g == "f" and a >= 18:
    print("You are a woman")
else:
    print("You are you!")
