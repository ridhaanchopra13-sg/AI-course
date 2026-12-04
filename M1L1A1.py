print("Hi I am Jarvis, what is your name?")
name = input()
print(f"Nice to meet you, {name}!")
print("How are you feeling today? (Good / Bad)")
feeling = input()
if feeling == "Good":
    print("I am glad to hear that.")
elif feeling == "Bad":
    print("I am sorry to hear that, hope things get better soon")
else:
    print("I see, sometimes its hard to put feelings into words")
print(f"It was nice chatting with you {name}, Goodbye.")