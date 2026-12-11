print("Hi!!! I am an AI chatbot. Enter your name : ")
name = input()
print(f"Hello {name} nice to meet you! How are you feeling today? (good/bad) : ")
mood = input().lower()
if mood == "good" :
    print("I am glad to hear that! :)")
elif mood == "bad" :
    print("I am sorry to hear that. Hope you get better soon. :(")
else :
    print("It is okay. :/")
print(f"It was nice talking to you {name}. See you next time!")

